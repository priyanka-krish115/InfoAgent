import anthropic
import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────
DEMO_MODE = True  # Set to False when you have API credits
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")  # Load from environment variable

app = Flask(__name__)
CORS(app)

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY) if not DEMO_MODE and ANTHROPIC_API_KEY else None
=
c(api_key=ANTHROPIC_API_KEY) if not DEMO_MODE else None
MODEL  = "claude-3-5-haiku-20241022"
# ─────────────────────────────────────────────
#  FAKE DATA SOURCES
# ─────────────────────────────────────────────
EMAILS = """
EMAIL-001 | From: sarah.chen@sequoiacap.com | To: arjun@nexuscorp.io | Date: 2024-01-15
Subject: Series A Term Sheet – NexusCorp
Body:
Hi Arjun, attached is our formal term sheet for the Series A round.
Key terms:
  • Valuation: $18M pre-money
  • Investment: $4M from Sequoia, with option for $1M from angels
  • Equity stake: 22.2% fully diluted
  • Board seat: 1 Sequoia representative
  • Pro-rata rights: Yes, up to next round
  • Liquidation preference: 1× non-participating
  • Anti-dilution: Broad-based weighted average
  • Closing deadline: February 15, 2024
We are very excited about NexusCorp's traction. Please review with your counsel and revert.
Warm regards, Sarah Chen | Partner, Sequoia Capital

EMAIL-002 | From: ops@awsactivate.com | To: dev@nexuscorp.io | Date: 2024-01-18
Subject: AWS Activate Credits Confirmed – $25,000
Body:
Your AWS Activate application has been approved. Credits: $25,000 valid for 12 months.
Account ID: 4821-9034-5512. Support tier: Business.

EMAIL-003 | From: priya.sharma@nexuscorp.io | To: arjun@nexuscorp.io | Date: 2024-01-22
Subject: Q1 Hiring Plan – 3 Key Roles
Body:
Arjun, as discussed, here are the three roles we're hiring for in Q1:
  1. Senior Full-Stack Engineer – ₹28–35 LPA, targeting Feb close
  2. Growth Marketing Lead – ₹18–22 LPA, targeting March close
  3. Customer Success Manager – ₹14–18 LPA, targeting March close
JDs are drafted. Do you want me to post on AngelList and LinkedIn this week?

EMAIL-004 | From: rohit.gupta@techcrunch.com | To: arjun@nexuscorp.io | Date: 2024-01-25
Subject: TechCrunch Disrupt – Speaking Slot Confirmed
Body:
Hi Arjun, pleased to confirm your 20-minute keynote slot at TC Disrupt, March 14, 2024.
Stage: Main Stage B. Rehearsal: March 13, 4 PM. Media kit deadline: Feb 28.

EMAIL-005 | From: legal@trilegalpartners.com | To: arjun@nexuscorp.io | Date: 2024-01-28
Subject: Series A Due Diligence Checklist
Body:
Dear Arjun, following our call, here is the due diligence checklist Sequoia requires:
  - Cap table (fully diluted)
  - Last 12 months financials (P&L + Balance Sheet)
  - Customer contracts (top 10 by ARR)
  - IP assignment agreements for all founders
  - Employment agreements
  - Board resolutions for previous funding rounds
Target submission: Feb 5, 2024.
"""

TEAM_CHAT = """
[WhatsApp – NexusCorp Founders & Leads | Jan 20, 2024, 10:14 AM]
Arjun: Team, urgent. Infosys demo pushed to Jan 26. Everyone needs to be ready by Jan 25 EOD.
Priya: Got it. I'll prep the deck and demo script.
Dev (Karan): Backend demo environment will be ready by Jan 24.
Sales (Meera): I'll confirm Infosys POC – Rajesh Kumar – and send calendar invite.
Arjun: Perfect. Meera, also find out if they want an NDA before the demo.

[Jan 22, 2024, 3:45 PM]
Meera: Update – Rajesh confirmed the Jan 26 demo at 3 PM IST via Zoom. No NDA needed, they have a standard MSA they'll send after.
Arjun: Great. Let's do a dry run Jan 25 at 5 PM.
Priya: Confirmed for dry run.
Karan: Will be there.

[Jan 23, 2024, 11:30 AM]
Karan: Deployed v2.3 to staging. New AI context engine is 40% faster than v2.1. Latency down to 1.2s avg.
Arjun: That's huge. Make sure that's front and center in the demo.
Priya: Adding a live latency counter to the demo slide – nice touch.

[Jan 25, 2024, 9:00 AM]
Arjun: Dry run done. Excellent work team. Three things to fix before 3 PM tomorrow:
  1. Slow down the onboarding walkthrough – Rajesh's team are non-technical.
  2. Add ROI calculator slide (Priya).
  3. Fix the graph rendering glitch on Chrome (Karan).
Priya: On it – ROI slide will be ready by noon.
Karan: Chrome fix deployed to staging at 8:55 AM. Tested on Chrome 120 and 121.

[Jan 26, 2024, 4:30 PM]
Meera: DEMO DONE!! Rajesh loved it. He's escalating to VP procurement. Potential deal size ₹48L/year.
Arjun: Outstanding!! 🎉 Meera, send a follow-up summary email today.
Priya: What a team! Sales cycle next steps?
Meera: Rajesh said procurement review takes 3–4 weeks. I'll schedule a follow-up call Feb 16.
"""

DOCUMENTS = """
DOCUMENT: Company Overview – NexusCorp
Last Updated: January 2024

Mission: Eliminate information chaos for fast-moving startups.
Product: AI-powered context engine that connects email, chat, docs, and financials into a single queryable workspace.
Founded: March 2023 | Headquarters: Bengaluru, India
Employees: 12 full-time, 3 contractors

LEADERSHIP & RESPONSIBILITIES:
  • Arjun Mehta – CEO & Co-founder | Strategy, investor relations, key accounts
  • Priya Sharma – CPO & Co-founder | Product roadmap, design, customer success
  • Karan Iyer – CTO & Co-founder | Engineering, infrastructure, AI/ML
  • Meera Nair – Head of Sales | Pipeline, demos, partnerships
  • Rohit Das – Head of Marketing | Brand, content, growth, PR
  • Ananya Pillai – Finance Lead | Accounting, payroll, investor reporting

PRODUCT ROADMAP 2024:
  Q1: AI Context Engine v3 launch (Feb), Infosys pilot close (Mar)
  Q2: Enterprise SSO + audit logs, 3 new integrations (Slack, Jira, Notion)
  Q3: US market entry, Series B prep, 100-customer milestone
  Q4: European expansion, API marketplace launch

UPCOMING EVENTS:
  Jan 26 – Infosys product demo (Zoom, 3 PM IST)
  Feb 15 – Series A term sheet closing deadline
  Feb 28 – TechCrunch media kit deadline
  Mar 13 – TC Disrupt rehearsal
  Mar 14 – TechCrunch Disrupt keynote (Main Stage B, 20 min)
  Apr 1  – AWS Activate credits expiry review

CUSTOMERS (Current):
  Total paying customers: 34
  Enterprise pilots: 2 (Infosys, MakeMyTrip)
  SMB customers: 32
  NPS score: 72
  Avg onboarding time: 3 days

KEY PARTNERSHIPS:
  AWS Activate – $25,000 credits
  NASSCOM 10,000 Startups – Cohort Member
  Google for Startups – Cloud credits $10,000
"""

FINANCIALS = """
FINANCIAL REPORT – NexusCorp | January 2024

MRR (Monthly Recurring Revenue): ₹18,40,000 (~$22,100)
ARR (Annual Recurring Revenue): ₹2,20,80,000 (~$2,65,200)
MRR Growth (MoM): +14.3%
Revenue Churn (Monthly): 1.8%
Net Revenue Retention: 118%

BURN RATE & RUNWAY:
  Gross Monthly Burn: ₹24,60,000
  Net Monthly Burn (after revenue): ₹6,20,000
  Cash in Bank: ₹1,12,00,000 (as of Jan 31, 2024)
  Runway at current net burn: 18.1 months
  Runway at gross burn: 4.6 months

FUNDING HISTORY:
  Pre-seed (Apr 2023): ₹60,00,000 – Angels (Rajan Anandan, Kunal Shah)
  Seed (Sep 2023): ₹1,80,00,000 – Blume Ventures + Kalaari Capital
  Series A (Pending): ₹3,32,00,000 (~$4M) – Sequoia Capital (term sheet received Jan 15)

BURN BREAKDOWN (Monthly):
  Salaries & Contractor Fees: ₹14,20,000 (57.7%)
  Cloud & Infrastructure (AWS, GCP): ₹3,80,000 (15.4%)
  Sales & Marketing: ₹2,60,000 (10.6%)
  Office & Admin: ₹1,40,000 (5.7%)
  Legal & Compliance: ₹1,20,000 (4.9%)
  Miscellaneous: ₹1,40,000 (5.7%)

UNIT ECONOMICS:
  CAC (Customer Acquisition Cost): ₹38,000
  LTV (Lifetime Value): ₹4,20,000
  LTV/CAC Ratio: 11.1× (excellent)
  Payback Period: 8.2 months
  Gross Margin: 74%

FINANCIAL TARGETS (Q1 2024):
  MRR Target: ₹25,00,000 by March 31
  New Customers: 12
  Series A Close: ₹3,32,00,000 by Feb 15
"""

# ─────────────────────────────────────────────
#  DEMO MODE RESPONSES (when API credits low)
# ─────────────────────────────────────────────
DEMO_RESPONSES = {
    "mrr": {
        "source": "Financials",
        "tool": "search_financials",
        "answer": "**MRR: ₹18.4L** (~$22,100)\n\n**Key Metrics:**\n• MoM Growth: +14.3%\n• ARR: ₹2.2Cr (~$265K)\n• Net Revenue Retention: 118%\n• Revenue Churn: 1.8%\n\n**Next Action:** With this strong growth trajectory, focus on hitting the Q1 target of ₹25L MRR by March 31."
    },
    "series": {
        "source": "Emails",
        "tool": "search_emails",
        "answer": "**Series A Term Sheet from Sequoia Capital**\n\n**Key Terms:**\n• Valuation: $18M pre-money\n• Investment: $4M (+ $1M from angels)\n• Equity Stake: 22.2% fully diluted\n• Board Seat: 1 Sequoia representative\n• Liquidation Preference: 1× non-participating\n• Anti-dilution: Broad-based weighted average\n• Closing Deadline: **February 15, 2024**\n\n**Next Action:** Review with counsel and finalize by Feb 15. Submit due diligence docs by Feb 5."
    },
    "runway": {
        "source": "Financials",
        "tool": "search_financials",
        "answer": "**Runway: 18.1 months** (at current net burn)\n\n**Financial Position:**\n• Cash in Bank: ₹1.12Cr\n• Net Monthly Burn: ₹6.2L\n• Gross Monthly Burn: ₹24.6L\n• Revenue: ₹18.4L MRR\n\n**Note:** At gross burn rate (without revenue), runway would be 4.6 months. Your strong revenue growth provides excellent cushion.\n\n**Next Action:** Close Series A by Feb 15 to extend runway significantly."
    },
    "team": {
        "source": "Team Chat",
        "tool": "search_team_chat",
        "answer": "**Latest Team Updates:**\n\n**Infosys Demo (Jan 26) ✅**\n• Demo completed successfully\n• Rajesh loved the presentation\n• Escalated to VP procurement\n• **Potential deal:** ₹48L/year\n• Next: Follow-up call on Feb 16 (procurement review takes 3-4 weeks)\n\n**Product Achievement:**\n• v2.3 deployed to staging\n• AI context engine 40% faster than v2.1\n• Latency down to 1.2s average\n\n**Next Action:** Meera to send follow-up summary to Rajesh."
    },
    "marketing": {
        "source": "Documents",
        "tool": "search_documents",
        "answer": "**Rohit Das** is Head of Marketing at NexusCorp.\n\n**Responsibilities:**\n• Brand strategy\n• Content creation\n• Growth initiatives\n• Public relations\n\n**Team Structure:**\n• CEO: Arjun Mehta (Strategy, investor relations)\n• CPO: Priya Sharma (Product roadmap, customer success)\n• CTO: Karan Iyer (Engineering, AI/ML)\n• Head of Sales: Meera Nair\n• Finance Lead: Ananya Pillai\n\n**Next Action:** Check Q1 hiring plan for Growth Marketing Lead role (₹18–22 LPA)."
    },
    "roadmap": {
        "source": "Documents",
        "tool": "search_documents",
        "answer": "**Q2 2024 Product Roadmap:**\n\n**Security & Compliance:**\n• Enterprise SSO integration\n• Audit logs\n\n**New Integrations (3):**\n• Slack\n• Jira\n• Notion\n\n**Additional Context:**\n• Q1: AI Context Engine v3 launch (Feb), Infosys pilot close (Mar)\n• Q3: US market entry, Series B prep, 100-customer milestone\n• Q4: European expansion, API marketplace\n\n**Next Action:** Coordinate with Karan (CTO) on Q2 technical requirements and timeline."
    }
}


def get_demo_response(query: str) -> dict:
    """Returns pre-computed response based on query keywords."""
    query_lower = query.lower()
    
    # Match query to demo responses
    if any(word in query_lower for word in ["mrr", "revenue", "monthly recurring"]):
        return DEMO_RESPONSES["mrr"]
    elif any(word in query_lower for word in ["series a", "term sheet", "sequoia", "funding offer"]):
        return DEMO_RESPONSES["series"]
    elif any(word in query_lower for word in ["runway", "burn rate", "cash"]):
        return DEMO_RESPONSES["runway"]
    elif any(word in query_lower for word in ["team", "demo", "infosys", "meeting", "client"]):
        return DEMO_RESPONSES["team"]
    elif any(word in query_lower for word in ["marketing", "responsible", "head of"]):
        return DEMO_RESPONSES["marketing"]
    elif any(word in query_lower for word in ["roadmap", "q2", "quarter"]):
        return DEMO_RESPONSES["roadmap"]
    else:
        # Default response
        return {
            "source": "Documents",
            "tool": "search_documents",
            "answer": "**Company Overview: NexusCorp**\n\n• **Mission:** Eliminate information chaos for fast-moving startups\n• **Product:** AI-powered context engine connecting email, chat, docs, and financials\n• **Founded:** March 2023, Bengaluru\n• **Team:** 12 full-time, 3 contractors\n• **Customers:** 34 paying (NPS: 72)\n• **Metrics:** ₹18.4L MRR, 18.1 months runway\n\n**Try asking about:** Series A terms, MRR, runway, team updates, or Q2 roadmap."
        }

# ─────────────────────────────────────────────
#  TOOL DEFINITIONS (for Router Agent)
# ─────────────────────────────────────────────
ROUTER_TOOLS = [
    {
        "name": "search_emails",
        "description": (
            "Search the company email archive. Use this for queries about: "
            "investor communications, term sheets, funding offers, vendor confirmations, "
            "HR topics, legal documents, partnerships, external meetings, or any topic "
            "that would typically arrive via email."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query to look up in emails"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "search_team_chat",
        "description": (
            "Search team chat messages (WhatsApp/Slack-style). Use this for queries about: "
            "internal team decisions, product updates, meeting outcomes, client demo results, "
            "sprint discussions, or anything decided or communicated within the team."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query to look up in team chat"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "search_documents",
        "description": (
            "Search company documents. Use this for queries about: "
            "company overview, team roles and responsibilities, product roadmap, "
            "upcoming events, customers, leadership structure, or any structured company information."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query to look up in documents"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "search_financials",
        "description": (
            "Search financial data and reports. Use this for queries about: "
            "MRR, ARR, burn rate, runway, funding history, budget breakdown, "
            "unit economics, cash position, or any financial metrics."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query to look up in financial data"}
            },
            "required": ["query"]
        }
    }
]

# ─────────────────────────────────────────────
#  AGENT 1 – ROUTER
# ─────────────────────────────────────────────
def router_agent(query: str) -> dict:
    """Decides which data source to search using tool/function calling."""
    if DEMO_MODE:
        # In demo mode, use keyword matching
        demo = get_demo_response(query)
        return {"tool": demo["tool"], "query": query, "source": demo["source"]}
    
    response = client.messages.create(
        model=MODEL,
        max_tokens=512,
        tools=ROUTER_TOOLS,
        tool_choice={"type": "any"},
        system=(
            "You are a routing agent for a personal executive AI system. "
            "Given a user query, decide which data source to search by calling the appropriate tool. "
            "Always call exactly one tool. Choose the most relevant source."
        ),
        messages=[{"role": "user", "content": query}]
    )

    tool_use_block = next(
        (block for block in response.content if block.type == "tool_use"), None
    )
    if not tool_use_block:
        return {"tool": "search_documents", "query": query, "source": "Documents"}

    tool_map = {
        "search_emails":    "Emails",
        "search_team_chat": "Team Chat",
        "search_documents": "Documents",
        "search_financials":"Financials"
    }
    return {
        "tool":   tool_use_block.name,
        "query":  tool_use_block.input.get("query", query),
        "source": tool_map.get(tool_use_block.name, "Documents")
    }

# ─────────────────────────────────────────────
#  AGENT 2 – SEARCH
# ─────────────────────────────────────────────
def search_agent(tool_name: str, search_query: str) -> str:
    """Searches the chosen data source and extracts key facts."""
    if DEMO_MODE:
        # In demo mode, return demo facts
        return "Demo mode: Facts extracted from " + tool_name
    
    source_map = {
        "search_emails":    EMAILS,
        "search_team_chat": TEAM_CHAT,
        "search_documents": DOCUMENTS,
        "search_financials":FINANCIALS
    }
    raw_data = source_map.get(tool_name, DOCUMENTS)

    response = client.messages.create(
        model=MODEL,
        max_tokens=800,
        system=(
            "You are a precise search agent. Given raw data and a query, "
            "extract ONLY the facts directly relevant to the query. "
            "Be concise. List specific numbers, names, dates, and decisions. "
            "Do not add commentary – just extracted facts in bullet points."
        ),
        messages=[{
            "role": "user",
            "content": f"DATA:\n{raw_data}\n\nQUERY: {search_query}\n\nExtract relevant facts:"
        }]
    )
    return response.content[0].text

# ─────────────────────────────────────────────
#  AGENT 3 – EXECUTIVE
# ─────────────────────────────────────────────
def executive_agent(original_query: str, facts: str, source: str) -> str:
    """Synthesises facts into a polished, actionable executive answer."""
    if DEMO_MODE:
        # In demo mode, return pre-computed answer
        demo = get_demo_response(original_query)
        return demo["answer"]
    
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=(
            "You are InfoAgent, a professional AI assistant for business executives. "
            "Your job is to convert raw facts into a crisp, professional, actionable answer. "
            "Tone: confident, direct, professional. "
            "Format: lead with the most critical information, use brief bullet points where helpful, "
            "end with one clear next action if applicable. "
            "Speak as if you retrieved this from the user's own data."
        ),
        messages=[{
            "role": "user",
            "content": (
                f"ORIGINAL QUESTION: {original_query}\n\n"
                f"SOURCE: {source}\n\n"
                f"EXTRACTED FACTS:\n{facts}\n\n"
                "Write the executive response:"
            )
        }]
    )
    return response.content[0].text

# ─────────────────────────────────────────────
#  FLASK ROUTES
# ─────────────────────────────────────────────
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "agent": "InfoAgent v1.0"})


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(force=True)
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "query is required"}), 400

    try:
        # Agent 1 – Router
        routing = router_agent(query)

        # Agent 2 – Search
        facts = search_agent(routing["tool"], routing["query"])

        # Agent 3 – Executive
        answer = executive_agent(query, facts, routing["source"])

        return jsonify({
            "answer":  answer,
            "sources": [routing["source"]],
            "trace": {
                "router": {
                    "decision": f"Routing to {routing['source']}",
                    "tool_called": routing["tool"],
                    "search_query": routing["query"]
                },
                "search": {
                    "source": routing["source"],
                    "facts_extracted": facts[:300] + "..." if len(facts) > 300 else facts
                },
                "executive": {
                    "action": "Synthesised executive response",
                    "tokens_used": "~" + str(len(answer.split()) * 2)
                }
            }
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    mode = "DEMO MODE" if DEMO_MODE else "LIVE MODE"
    print(f"🚀 InfoAgent backend starting on http://localhost:5000 ({mode})")
    if DEMO_MODE:
        print("⚠️  Running in DEMO MODE - Set DEMO_MODE=False and add API credits for live operation")
    app.run(port=5000, debug=True)
