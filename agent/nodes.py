from agent.tools import tavily_search, stream_llm

def research_node(state: dict) -> dict:
    user_msg = state.get("user_message", "")
    print(f"\n[STEP 1] Researching: {user_msg}")
    
    # Always search for context
    context = tavily_search(user_msg)
    state["research_notes"] = context
    return state

def analysis_node(state: dict) -> dict:
    print(f"[STEP 2] Analyzing data...")
    notes = state.get("research_notes", "")
    
    # Create a quick analysis internally
    analysis_prompt = f"Analyze these search results for key facts and technical details:\n\n{notes}"
    analysis_text = ""
    for chunk in stream_llm(analysis_prompt):
        analysis_text += chunk
    
    state["analysis"] = analysis_text
    return state

def synthesis_node(state: dict) -> dict:
    print(f"[STEP 3]  Synthesizing final answer...")
    analysis = state.get("analysis", "")
    user_msg = state.get("user_message", "")
    
    # We pass the instruction to the main loop via the 'prompt' key
    state["prompt"] = f"""
    Based on this analysis: {analysis}
    Provide a comprehensive, friendly answer to the user: "{user_msg}"
    """
    return state