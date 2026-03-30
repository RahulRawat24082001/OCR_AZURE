'''
Main Execution entry point for the compliance QA Pipeline.
'''

import json
from textwrap import indent
import uuid
import logging
from pprint import pprint

from dotenv import load_dotenv
load_dotenv(override=True)

from backend.src.graph.workflow import app

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger('brand-gaurdian-logger')

def run_cli_simulation():
    '''
    Simulates the video compliance audit request
    '''

    # generate uuid for sessions
    session_id = str(uuid.uuid4())
    logger.info(f"Starting Audit Session : {session_id}")

    # Defining Enitial States
    initial_inputs = {
        "video_url" : "https://youtu.be/dT7S75eYhcQ",
        "video_id" : f"vid_{session_id[:8]}",
        "compliance_results" : [],
        "errors" : []
    }

    print("\n------------Initializing the Workflow------------------------")
    print(f"Inputs Payload: {json.dumps(initial_inputs,indent=2)}")

    try:
        final_state = app.invoke(initial_inputs)
        print("\n---------------Workflow Execution is complete--------------------")

        print("\n Compliance Audit report ==")
        print(f"Video Id : {final_state.get('video_id')}")
        print(f"Status : {final_state.get('final_status')}")
        print("\n [Violations Detected]")
        results = final_state.get('Compliance_Results',[])

        if results:
            for issue in results:
                print(f" - [{issue.get('severity')}] [{issue.get('category')}] : [{issue.get('description')}]")

        else:
            print("No violations Detected...................")
        print("\n [Final Summary]")
        print(final_state.get('final_report'))

    except Exception as e:
        logger.error(f"Workflow Execution Failed: {str(e)}")
        raise e


if __name__ == "__main__":
    run_cli_simulation()
