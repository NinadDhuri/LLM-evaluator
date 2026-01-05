HOBBY_PROMPT = """
A college student enjoys graphic design and makes posters for college events. They are unsure whether this can
become a reliable income source. Suggest:
● Five alternative target markets
● Three low-risk ways to test if this can become a business
● One skill they should focus on learning next to improve their income potential.
Write as if advising someone with limited capital and high uncertainty.

Output your response in valid JSON format with the following structure:
{
    "idea_name": "Name of the business idea",
    "target_markets": ["Market 1", "Market 2", "Market 3", "Market 4", "Market 5"],
    "low_risk_tests": ["Test 1", "Test 2", "Test 3"],
    "skill_to_learn": "Skill",
    "clarity_score": 1-10 (how clear is the path),
    "feasibility_score": 1-10 (how easy to start),
    "next_steps": "Brief summary of immediate next steps"
}
"""
