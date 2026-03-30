'''
This module defines DAG : Directed Acyclic Graph that orechestrates the video compliance
audit process.
It Connects the nodes using the stategraph from LangGraph

START -> index_video_node -> audit_content_node -> END
'''

from langgraph.graph import StateGraph, END
from backend.src.graph.state import VideoAuditState
from backend.src.graph.nodes import (index_video_node,audio_content_node)

def create_graph():
    '''
    Constructs and compiles a Langgraph workflow
    and returns a compile graph or a runnable graph object for execution.
    '''

    # Initializing the Graph with State Schema

    workflow = StateGraph(VideoAuditState)
    # Add the nodes
    workflow.add_node("indexer",index_video_node)
    workflow.add_node("auditor",audio_content_node)

    # Define the entry point : Indexer
    workflow.set_entry_point("indexer")

    # Defining Edges
    workflow.add_edge("indexer","auditor")
    #Once the audit is comile the workflow will end
    workflow.add_edge("auditor",END)

    app = workflow.compile()
    return app

# expose this runnable app
app = create_graph()