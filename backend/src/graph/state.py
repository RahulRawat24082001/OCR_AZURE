import operator 
from typing import Annotated, List, Dict, Optional, Any, TypedDict

# Defining our schema

class ComplianceIssue(TypedDict):
    category : str 
    description : str # Specific detail of voilation
    severity : str # CRITICAL | WARNING
    timestamp : Optional[str]

    # define the global graph state

class VideoAuditState(TypedDict):
    '''
    Defines the data schema for laggraph execution content.
    Main container hold the all information about the audit right from
    the intial URL to final report.
    '''

    #input Parameters

    video_url : str
    video_id : str

    # ingestion and extraction data
    local_file_path : Optional[str]
    video_metadata : Dict[str,Any] # {"duration" : 15, "resolution" :   "1080p"}
    transcript : Optional[str] # Fully extracted speech to text
    ocr_text : List[str]


    # analysis output
    compliance_results : Annotated[List[ComplianceIssue],operator.add]

    # final deliverables: 
    final_status : str # PASS | FAIL
    final_report : str # markdown format

    #system observability
    # errors : API Timeout, system level errors

    errors : Annotated[List[str], operator.add]