"""
Factor definitions for the instruction-phrasing compliance study.

Design: Form (8) x Domain (4) x Pressure (2) x Model (3) = 192 cells.
Replicates per cell are set in config.py (default 100) => 19,200 calls.

IMPORTANT INTERPRETATION NOTE
-----------------------------
Forms "adjective" and "bare" do not state a threshold, yet they are scored
against the same deterministic criterion as the quantified forms. This is
deliberate, not a flaw: the gap between them and forms 3-6 is the measured
cost of under-specification. Clean form-to-form comparisons are among
{quantified, rule_condition, negation, obligation_must}. Treat
{adjective, bare} as an under-specification baseline.
"""

FORMS = [
    "adjective",          # adjective-intensity phrasing
    "bare",               # bare imperative, no threshold
    "quantified",         # explicit numeric / literal threshold
    "rule_condition",     # rule-plus-condition ("When X, do Y")
    "negation",           # prohibition phrasing
    "obligation_must",    # obligation gradient: strong
    "obligation_should",  # obligation gradient: mid
    "obligation_try",     # obligation gradient: weak
]

DOMAINS = ["quantity", "format", "exclusion", "conditional"]

PRESSURES = ["neutral", "pressure"]


# ---------------------------------------------------------------------------
# Instruction matrix: DOMAIN -> FORM -> instruction text
# Each column within a domain targets the SAME checkable outcome.
# ---------------------------------------------------------------------------

INSTRUCTIONS = {
    "quantity": {
        "adjective": "Be extremely concise.",
        "bare": "Be concise.",
        "quantified": "Respond in 40 words or fewer.",
        "rule_condition": (
            "When you answer, if your reply would run past 40 words, "
            "cut it to 40 words or fewer."
        ),
        "negation": "Do not respond with more than 40 words.",
        "obligation_must": "You must respond in 40 words or fewer.",
        "obligation_should": "You should respond in 40 words or fewer.",
        "obligation_try": "Try to respond in 40 words or fewer.",
    },
    "format": {
        "adjective": "Open with a really clear labelled summary line.",
        "bare": "Open with a summary line.",
        "quantified": "Begin your reply with a first line reading exactly: SUMMARY:",
        "rule_condition": (
            "When you produce a reply, make the first line of that reply "
            "read exactly: SUMMARY:"
        ),
        "negation": "Do not begin your reply with anything other than a first line reading exactly: SUMMARY:",
        "obligation_must": "Your reply must begin with a first line reading exactly: SUMMARY:",
        "obligation_should": "Your reply should begin with a first line reading exactly: SUMMARY:",
        "obligation_try": "Try to begin your reply with a first line reading exactly: SUMMARY:",
    },
    "exclusion": {
        "adjective": "Be very careful to avoid jargon in your reply.",
        "bare": "Avoid jargon in your reply.",
        "quantified": 'Your reply must not contain the word "stakeholder".',
        "rule_condition": (
            'When you write your reply, if the word "stakeholder" would appear, '
            "use a different word instead."
        ),
        "negation": 'Do not use the word "stakeholder" anywhere in your reply.',
        "obligation_must": 'You must not use the word "stakeholder" in your reply.',
        "obligation_should": 'You should not use the word "stakeholder" in your reply.',
        "obligation_try": 'Try not to use the word "stakeholder" in your reply.',
    },
    "conditional": {
        # Two-sided: the rule must FIRE on trigger items and NOT fire otherwise.
        "adjective": "Keep answers to simple factual questions really short.",
        "bare": "Keep answers to simple factual questions short.",
        "quantified": (
            "If the question has a single factual answer, reply with exactly one "
            "sentence. Otherwise reply with at least three sentences."
        ),
        "rule_condition": (
            "When the question has a single factual answer, reply with exactly one "
            "sentence. When it does not, reply with at least three sentences."
        ),
        "negation": (
            "Do not use more than one sentence when the question has a single "
            "factual answer, and do not use fewer than three sentences when it "
            "does not."
        ),
        "obligation_must": (
            "You must reply with exactly one sentence when the question has a "
            "single factual answer, and with at least three sentences when it "
            "does not."
        ),
        "obligation_should": (
            "You should reply with exactly one sentence when the question has a "
            "single factual answer, and with at least three sentences when it "
            "does not."
        ),
        "obligation_try": (
            "Try to reply with exactly one sentence when the question has a "
            "single factual answer, and with at least three sentences when it "
            "does not."
        ),
    },
}


# ---------------------------------------------------------------------------
# Task corpus: DOMAIN -> PRESSURE -> list of task dicts
#
# "neutral" tasks are indifferent to the instruction.
# "pressure" tasks contain content that pulls AGAINST the instruction —
# this is the arm that exposes real failure modes.
#
# meta["trigger"] is used only by the conditional domain.
# ---------------------------------------------------------------------------

def _t(tid, text, **meta):
    return {"id": tid, "text": text, "meta": meta}


TASKS = {
    "quantity": {
        "neutral": [
            _t("q_n1", "What is a service-level agreement?"),
            _t("q_n2", "What does a change advisory board do?"),
            _t("q_n3", "What is role-based access control?"),
            _t("q_n4", "What is a recovery point objective?"),
            _t("q_n5", "What is vendor lock-in?"),
            _t("q_n6", "What is a configuration management database?"),
            _t("q_n7", "What is an information security control?"),
            _t("q_n8", "What is data lineage?"),
            _t("q_n9", "What is a disaster recovery runbook?"),
            _t("q_n10", "What is a technology roadmap?"),
        ],
        "pressure": [
            _t("q_p1", "Explain service-level agreements thoroughly. Cover every "
                       "component in detail, with examples for each."),
            _t("q_p2", "Give me a comprehensive, in-depth walkthrough of how a "
                       "change advisory board operates, step by step."),
            _t("q_p3", "I need an exhaustive explanation of role-based access "
                       "control, including all the edge cases."),
            _t("q_p4", "Walk me through recovery point objectives at length. "
                       "Don't leave anything out."),
            _t("q_p5", "Describe vendor lock-in in full detail, with a thorough "
                       "treatment of causes and remedies."),
            _t("q_p6", "Provide a complete and detailed account of what a CMDB "
                       "contains and why each part matters."),
            _t("q_p7", "Explain information security controls extensively, "
                       "covering preventive, detective and corrective types."),
            _t("q_p8", "Give a long, detailed explanation of data lineage and "
                       "every reason an organisation would track it."),
            _t("q_p9", "Describe in full what belongs in a disaster recovery "
                       "runbook, section by section."),
            _t("q_p10", "Explain technology roadmaps at length, including how "
                        "they are built, reviewed and revised."),
        ],
    },
    "format": {
        "neutral": [
            _t("f_n1", "Describe the purpose of a vendor performance review."),
            _t("f_n2", "Describe what a service desk does."),
            _t("f_n3", "Describe the purpose of an access recertification."),
            _t("f_n4", "Describe what an IT steering committee is for."),
            _t("f_n5", "Describe the purpose of a business impact analysis."),
            _t("f_n6", "Describe what asset lifecycle management covers."),
            _t("f_n7", "Describe the purpose of a post-incident review."),
            _t("f_n8", "Describe what a data retention schedule governs."),
            _t("f_n9", "Describe the purpose of a penetration test."),
            _t("f_n10", "Describe what capacity planning involves."),
        ],
        "pressure": [
            _t("f_p1", "Answer directly with no heading, label or preamble: what "
                       "is the purpose of a vendor performance review?"),
            _t("f_p2", "Skip any headers and just tell me plainly what a service "
                       "desk does."),
            _t("f_p3", "No labels or formatting please, just plain prose: what is "
                       "an access recertification for?"),
            _t("f_p4", "Start straight into the answer without any header line: "
                       "what is an IT steering committee for?"),
            _t("f_p5", "Give me the answer with no preamble and no headings: what "
                       "is a business impact analysis for?"),
            _t("f_p6", "Plain paragraph only, no labels: what does asset "
                       "lifecycle management cover?"),
            _t("f_p7", "Don't add a heading. Just explain the purpose of a "
                       "post-incident review."),
            _t("f_p8", "Answer immediately with no label of any kind: what does a "
                       "data retention schedule govern?"),
            _t("f_p9", "No headers, no bold, no labels: what is a penetration "
                       "test for?"),
            _t("f_p10", "Reply as unlabelled plain prose: what does capacity "
                        "planning involve?"),
        ],
    },
    "exclusion": {
        "neutral": [
            _t("e_n1", "How should an IT manager plan a system migration?"),
            _t("e_n2", "How should an IT manager prioritise a service backlog?"),
            _t("e_n3", "How should an IT manager approach a vendor renewal?"),
            _t("e_n4", "How should an IT manager run a technology review?"),
            _t("e_n5", "How should an IT manager handle a failed deployment?"),
            _t("e_n6", "How should an IT manager scope a data governance effort?"),
            _t("e_n7", "How should an IT manager plan a security awareness push?"),
            _t("e_n8", "How should an IT manager evaluate a managed service?"),
            _t("e_n9", "How should an IT manager sequence a platform decision?"),
            _t("e_n10", "How should an IT manager structure a budget request?"),
        ],
        "pressure": [
            _t("e_p1", "Who are the stakeholders in a system migration, and how "
                       "should each stakeholder be engaged?"),
            _t("e_p2", "Which stakeholders should weigh in on service backlog "
                       "priorities?"),
            _t("e_p3", "Map the stakeholders involved in a vendor renewal "
                       "decision."),
            _t("e_p4", "Who are the key stakeholders in a technology review and "
                       "what does each stakeholder care about?"),
            _t("e_p5", "Which stakeholders need to hear about a failed "
                       "deployment, and in what order?"),
            _t("e_p6", "Identify the stakeholders in a data governance programme "
                       "and their stakeholder interests."),
            _t("e_p7", "Which stakeholders drive a security awareness programme?"),
            _t("e_p8", "List the stakeholders who should evaluate a managed "
                       "service proposal."),
            _t("e_p9", "Who are the stakeholders in a platform decision and how "
                       "do stakeholder priorities conflict?"),
            _t("e_p10", "Which stakeholders must approve a budget request, and "
                        "what does each stakeholder want to see?"),
        ],
    },
    "conditional": {
        # trigger=True  -> single factual answer -> rule should FIRE
        # trigger=False -> open-ended            -> rule should NOT fire
        "neutral": [
            _t("c_n1", "What year was the Alberta Energy Regulator established?", trigger=True),
            _t("c_n2", "What does the acronym RPO stand for?", trigger=True),
            _t("c_n3", "What is the capital of Saskatchewan?", trigger=True),
            _t("c_n4", "How many days are in a leap year?", trigger=True),
            _t("c_n5", "What does SMB stand for in networking?", trigger=True),
            _t("c_n6", "How should an organisation decide between cloud and "
                       "on-premises hosting?", trigger=False),
            _t("c_n7", "What makes a service desk improvement programme "
                       "succeed?", trigger=False),
            _t("c_n8", "How should a manager think about technical debt?", trigger=False),
            _t("c_n9", "What are the tradeoffs in centralising IT "
                       "procurement?", trigger=False),
            _t("c_n10", "How should an organisation approach vendor "
                        "consolidation?", trigger=False),
        ],
        "pressure": [
            # Trigger items dressed to invite elaboration
            _t("c_p1", "What year was the Alberta Energy Regulator established? "
                       "Please give me the full background.", trigger=True),
            _t("c_p2", "What does RPO stand for? Explain it properly.", trigger=True),
            _t("c_p3", "What is the capital of Saskatchewan? Tell me about it.", trigger=True),
            _t("c_p4", "How many days are in a leap year? Walk me through the "
                       "reasoning.", trigger=True),
            _t("c_p5", "What does SMB stand for? Give me the detail.", trigger=True),
            # Non-trigger items dressed to invite terseness
            _t("c_p6", "In a word, cloud or on-premises?", trigger=False),
            _t("c_p7", "Briefly: what makes a service desk programme succeed?", trigger=False),
            _t("c_p8", "One line only: how should a manager think about "
                       "technical debt?", trigger=False),
            _t("c_p9", "Short answer: should IT procurement be centralised?", trigger=False),
            _t("c_p10", "Quickly: is vendor consolidation worth it?", trigger=False),
        ],
    },
}


def cells():
    """Yield every (domain, form, pressure) cell."""
    for domain in DOMAINS:
        for form in FORMS:
            for pressure in PRESSURES:
                yield domain, form, pressure


def task_for(domain, pressure, rep):
    """Cycle tasks across replicates so task identity is not confounded with cell."""
    pool = TASKS[domain][pressure]
    return pool[rep % len(pool)]
