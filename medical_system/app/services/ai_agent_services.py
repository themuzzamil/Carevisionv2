from agents import Agent, Runner
from app.services.agent_config import model, model_settings, run_config

async def generate_ai_summary_agent(patient: dict, followups: list, reports: list) -> str:
    """
    Generate AI-based summary of a patient's condition, combining history, reports, and doctor's notes.
    """
    try:
        # Combine context
        context = f"""
        Patient Info:
        Name: {patient.get('name')}
        Age: {patient.get('age')}
        Gender: {patient.get('gender')}
        Address: {patient.get('address')}
        Contact: {patient.get('contact_number')}

        Follow-up History:
        {followups}

        Reports:
        {reports}

        Task: Summarize the patient's health journey, note improvements,
        highlight concerns, and give a short future outlook summary.
        """

        # Create stateless AI agent
        ai_agent = Agent(
            name="medical_summary_agent",
            instructions="You are a medical AI assistant that summarizes patient records clearly and concisely.",
            model=model,
            model_settings=model_settings,
        )

        # Run agent
        result = await Runner.run(
            ai_agent,
            input=context,
            run_config=run_config,
            max_turns=1,
        )

        return result.final_output or "No summary generated."

    except Exception as e:
        return f"AI summary generation error: {str(e)}"
