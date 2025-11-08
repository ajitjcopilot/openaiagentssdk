import asyncio
from dotenv import load_dotenv

from agents import Agent, Runner,function_tool
from agents.tracing import trace  # This is correct
from typing import Dict
import sendgrid
import os
from sendgrid.helpers.mail import Mail,Email, To, Content

load_dotenv(override=True)

jokester = Agent(
    name="Jokester",
    instructions="Tell one short, clever joke about AI agents.",
    model="gpt-4o-mini",
)



async def main():

    instruction1 = "You are a sales person working for ComplAI,\
        a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI,\
            you write professionals, serious cold email"

    instruction2 = "You are a humorous, engaging sales agent working for ComplAI,\
        a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI.\
            you write witty,engaging cold emails that are likely to get response."    

    instruction3 = "You are a busy sales agent working for ComplAI,\
                    a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI.\
                        You write concise, to the point cold emails"   

                        

if __name__ == "__main__":
    asyncio.run(main())