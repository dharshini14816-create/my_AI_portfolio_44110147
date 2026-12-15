
import streamlit as st
import pandas as pd
from groq import Groq
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
from xml.sax.saxutils import escape

# Page Configuration
st.set_page_config(
    page_title="Event Registration Insight",
    page_icon="📊",
    layout="wide"
)

# Groq API Configuration
groq_api_key = st.secrets.get("GROQ_API_KEY", "")

if groq_api_key and groq_api_key != "your_groq_api_key_here":
    client = Groq(api_key=groq_api_key)
else:
    client = None


# AI Response Function
def generate_ai_response(prompt):
    if client is None:
        return "Groq API key is missing."

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"AI generation failed: {error}"


# Groq Connection Test
if st.button("Test Groq API Connection"):

    if client is None:
        st.error("Groq API key is missing.")

    else:
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "user",
                        "content": "Reply with: Groq connection successful!"
                    }
                ],
                max_tokens=50
            )

            st.success("Groq API connected successfully!")
            st.write(response.choices[0].message.content)

        except Exception as error:
            st.error(f"Groq API connection failed: {error}")


# Application Title
st.title("Event Registration Insight & Mailer")
st.write("Upload your event registration dataset to get started.")


# Required Columns
required_columns = [
    "reg_id",
    "event_name",
    "department",
    "year_of_study",
    "registered_on",
    "attended",
    "feedback_score"
]


# CSV Upload
uploaded_file = st.file_uploader(
    "Upload Event Registration CSV",
    type=["csv"]
)

if uploaded_file is None:

    st.info("Please upload an event registration CSV file.")

else:

    try:
        df = pd.read_csv(uploaded_file)

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:

            st.error(
                "Missing required columns: "
                + ", ".join(missing_columns)
            )

        elif df.empty:

            st.warning("The uploaded CSV file is empty.")

        else:

            st.success("CSV file uploaded successfully!")

            # Dataset Preview
            st.subheader("Dataset Preview")
            st.dataframe(
                df.head(10),
                use_container_width=True
            )


            # Overall Statistics
            st.subheader("Overall Statistics")

            total_registrations = len(df)

            total_attended = (
                df["attended"].astype(str).str.strip().str.lower() == "yes"
            ).sum()

            attendance_rate = (
                total_attended / total_registrations
            ) * 100

            average_feedback = pd.to_numeric(
                df["feedback_score"],
                errors="coerce"
            ).mean()

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Registrations",
                total_registrations
            )

            col2.metric(
                "Attended",
                int(total_attended)
            )

            col3.metric(
                "Attendance Rate",
                f"{attendance_rate:.2f}%"
            )

            col4.metric(
                "Average Feedback",
                f"{average_feedback:.2f}"
                if pd.notna(average_feedback) else "N/A"
            )


            # Event-wise Analysis
            st.subheader("Event-wise Analysis")

            event_stats = df.groupby("event_name").agg(
                total_registrations=("reg_id", "count"),

                total_attended=(
                    "attended",
                    lambda x: (
                        x.astype(str).str.strip().str.lower() == "yes"
                    ).sum()
                ),

                average_feedback=("feedback_score", "mean")

            ).reset_index()

            event_stats["attendance_rate"] = (
                event_stats["total_attended"]
                / event_stats["total_registrations"]
            ) * 100

            st.dataframe(
                event_stats,
                use_container_width=True
            )


            # Department-wise Analysis
            st.subheader("Department-wise Analysis")

            department_stats = df.groupby("department").agg(
                total_registrations=("reg_id", "count"),

                total_attended=(
                    "attended",
                    lambda x: (
                        x.astype(str).str.strip().str.lower() == "yes"
                    ).sum()
                ),

                average_feedback=("feedback_score", "mean")

            ).reset_index()

            department_stats["attendance_rate"] = (
                department_stats["total_attended"]
                / department_stats["total_registrations"]
            ) * 100

            st.dataframe(
                department_stats,
                use_container_width=True
            )


            # Dataset Information
            st.subheader("Dataset Information")

            st.write("Total registrations:", len(df))
            st.write("Total columns:", len(df.columns))


            # AI-Generated Event Insights
            st.subheader("AI-Generated Event Insights")

            if st.button("Generate Event Insights"):

                with st.spinner("Analyzing event registration data..."):

                    summary = f"""
                    Total Registrations: {total_registrations}
                    Total Attended: {total_attended}
                    Attendance Rate: {attendance_rate:.2f}%
                    Average Feedback: {average_feedback}

                    Event-wise Analysis:
                    {event_stats.to_string(index=False)}

                    Department-wise Analysis:
                    {department_stats.to_string(index=False)}
                    """

                    prompt = f"""
                    Analyze the following event registration data.

                    Provide:

                    1. Overall performance.
                    2. Best performing event.
                    3. Department-wise participation.
                    4. Attendance observations.
                    5. Suggestions for future events.

                    Use simple English and clear headings.

                    Data:
                    {summary}
                    """

                    insights = generate_ai_response(prompt)

                    st.markdown("### Event Analysis Results")
                    st.write(insights)


            # Thank-You Email Generator
            st.subheader("Thank-You Email Generator")

            participant_name = st.text_input(
                "Enter Participant Name"
            )

            selected_event = st.selectbox(
                "Select Event",
                df["event_name"].dropna().unique()
            )

            selected_department = st.selectbox(
                "Select Department",
                df["department"].dropna().unique()
            )

            if "generated_email" not in st.session_state:
                st.session_state.generated_email = ""

            if st.button("Generate Thank-You Email"):

                if not participant_name.strip():

                    st.warning("Please enter the participant name.")

                
                else:
                    prompt = f"""
                    Write a friendly and professional thank-you email.

                    Participant Name: {participant_name.strip()}
                    Event Name: {selected_event}
                    Department: {selected_department}

                    Requirements:
                    - Include a suitable subject.
                    - Address the participant by name.
                    - Thank them for attending.
                    - Mention their department.
                    - Encourage future participation.
                    - End with "Best regards, Event Organizing Team".
                    - Do not include placeholders.
                    - Keep the email short and professional.
                    """

                    email = generate_ai_response(prompt)
                    st.session_state.generated_email = email


            # Display Generated Email
            if st.session_state.generated_email:

                email = st.session_state.generated_email

                st.subheader("Generated Thank-You Email")
                st.write(email)

                if "{" in email or "}" in email:
                    st.warning("Please check unfilled placeholders.")

                else:
                    st.success("Placeholder check completed!")


                # Generate PDF
                pdf_buffer = BytesIO()

                pdf = SimpleDocTemplate(
                    pdf_buffer,
                    pagesize=A4
                )

                styles = getSampleStyleSheet()
                content = []

                content.append(
                    Paragraph(
                        "Thank-You Email",
                        styles["Title"]
                    )
                )

                content.append(Spacer(1, 20))

                for line in email.split("\n"):

                    if line.strip():

                        content.append(
                            Paragraph(
                                escape(line),
                                styles["Normal"]
                            )
                        )

                        content.append(Spacer(1, 12))

                pdf.build(content)


                # PDF Download Button
                st.download_button(
                    label="Download Thank-You Email PDF",
                    data=pdf_buffer.getvalue(),
                    file_name="Thank_You_Email.pdf",
                    mime="application/pdf"
                )


    except Exception as error:

        st.error(
            f"Unable to process the CSV file: {error}"
        )


            