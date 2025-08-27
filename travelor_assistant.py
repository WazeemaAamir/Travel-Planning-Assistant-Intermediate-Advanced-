from agents import Agent, Runner, RunContextWrapper, trace
from connection import config
from pydantic import BaseModel
from dotenv import load_dotenv
import asyncio

load_dotenv()

# ------------------ Travel Planning Assistant ------------------ #

class TravelQuery(BaseModel):
    trip_type: str           # adventure / cultural / business
    traveler_profile: str    # solo / family / executive / medical_student / doctor


# Example traveler context
traveler = TravelQuery(
    trip_type="adventure",
    traveler_profile="solo"
)


# Dynamic Instructions
async def travel_dynamic_instructions(ctx: RunContextWrapper[TravelQuery], agent: Agent):
    trip = ctx.context.trip_type.lower()
    profile = ctx.context.traveler_profile.lower()

    # Adventure + Solo
    if trip == "adventure" and profile == "solo":
        return """
        For a solo adventure traveler: Explore thrilling activities like hiking, rafting, 
        or zip-lining. Stay in social hostels where you can meet like-minded travelers. 
        Join guided group tours for both safety and companionship. Always carry essential 
        safety gear and share your itinerary with someone you trust.
        """

    # Cultural + Family
    elif trip == "cultural" and profile == "family":
        return """
        For a cultural family trip: Visit educational attractions, heritage sites, and 
        interactive museums that engage both kids and adults. Choose family-friendly 
        accommodations with larger rooms and kid services. Plan shorter, balanced days 
        to keep everyone energized and engaged.
        """

    # Business + Executive
    elif trip == "business" and profile == "executive":
        return """
        For an executive business traveler: Prioritize efficiency and convenience. Book 
        accommodations close to the airport or city center with business amenities, 
        reliable high-speed wifi, and conference facilities. Utilize premium lounges 
        and airport fast-track services to maximize productivity.
        """

    # Medical Student
    elif profile == "medical_student":
        return """
        For a medical student traveler: Focus on affordable accommodations near hospitals, 
        universities, or research centers. Explore opportunities for medical conferences, 
        workshops, or educational tours. Balance study with relaxation by visiting local 
        cultural or historical sites.
        """

    # Doctor
    elif profile == "doctor":
        return """
        For a doctor traveler: Prioritize comfort and efficiency. Book hotels with wellness 
        facilities (like spas or gyms) to balance a busy schedule. If attending medical 
        conferences, ensure reliable wifi, business centers, and proximity to the venue. 
        Consider upgrading to premium lounges for stress-free travel.
        """

    # Default Fallback
    else:
        return f"""
        For your trip type ({trip}) and traveler profile ({profile}), we will prepare 
        customized travel recommendations. Please refine your preferences for more 
        specific suggestions.
        """


# Create the agent
travel_agent = Agent(
    name="TravelPlannerAgent",
    instructions=travel_dynamic_instructions,
)

# Runner
async def main():
    with trace("Travel Planning Assistant"):
        result = await Runner.run(
        travel_agent,
        "",   # Leave blank or neutral
        run_config=config,
        context=traveler
         )
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
