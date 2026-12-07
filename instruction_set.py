# ▶️ RUN: the application
INSTRUCTIONS = {
# zero_shot_prompt
"zero_shot_prompt": (
    """Analyse the pair of research papers.
    Identify the main scientific claim on which Paper A and
    Paper B disagree and classify the conflict.

    Use exactly ONE of these conflict type:
    - contradictory_results
    - methodological_disagreement
    - replication_failure
    - definition_scope_mismatch
    - effect_size_disagreement
    - outdated_information

    Explain the disagreement in 2-4 sentences.
    Base your analysis only on the provided text.
    Do not invent or assume information.

    Return ONLY valid JSON with exactly these fields
    for each pair:
    {
        "pair_1": {
            "conflicting_claim": "...",
            "conflict_type": "...",
            "explanation": "..."
        }
    }
    
    Paper_A:
    {Paper_A}
    
    Paper_B:
    {Paper_B}
    """
),
#few_shot_prompt
"few_shot_prompt": (
    """You are a scientific research assistant. Identify
    and classify the main conflict in each pair of papers.

    Allowed conflict types:
    - contradictory_results
    - methodological_disagreement
    - replication_failure
    - definition_scope_mismatch
    - effect_size_disagreement
    - outdated_information

    Example:

    Paper A: A study reports that Method X improves
    classification accuracy.

    Paper B: A later study finds that Method X does not
    improve accuracy when tested against stronger baselines.

    Expected output:
    {
        "conflicting_claim": "Whether Method X improves
        classification accuracy.",
        "conflict_type": "replication_failure",
        "explanation": "Paper A reports an improvement,
        whereas Paper B fails to reproduce this finding
        using stronger baselines."
    }

    Apply the same approach to each supplied pair.
    Analyse pairs independently and explain each conflict
    in 2-4 sentences. Use only evidence from the text.

    Return ONLY valid JSON with these fields for every pair:
    "conflicting_claim", "conflict_type", "explanation".
    
    Paper_A:
    {Paper_A}
    
    Paper_B:
    {Paper_B}
    """
),
# Structured_Reasoning
"Structured_Reasoning": (
    """Analyse each pair of research papers using the following steps:

    1. Identify the main claim or finding of each paper.
    2. Compare their findings and identify the disagreement.
    3. Determine the underlying reason for the conflict.
    4. Assign exactly ONE of the following conflict_type:
       - contradictory_results
       - methodological_disagreement
       - replication_failure
       - definition_scope_mismatch
       - effect_size_disagreement
       - outdated_information
    5. Explain the conflict in 2-4 sentences.

    Base your classification only on the supplied text.
    Do not introduce unsupported assumptions.

    Return ONLY valid JSON with the fields:
    {
        "pair_1": {
            "conflicting_claim": "...",
            "conflict_type": "...",
            "explanation": "..."
        }
    }
    Paper_A:
    {Paper_A}
    
    Paper_B:
    {Paper_B}
    """
  )
}
