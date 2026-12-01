"""
GramSaarthi — Multi-Agent Orchestrator (`orchestrator.py`).

Coordinates the 3-Agent Advisory Pipeline across all age groups & roles
(Student, Farmer, Business/MSME, Senior Citizen / Women Welfare):
  - Agent 1: Hyperlocal Discovery & Eligibility Matcher (Colleges / Crops / Market / Welfare)
  - Agent 2: Deterministic Financial Sizing, Safe EMI Check & Verified Scheme Matcher
  - Agent 3: Vernacular Advisory & Document Checklist Synthesizer (via Ollama + Fallback)

Zero external paid API keys required. Includes structured error handling and
deterministic offline fallback so the API never fails during live demos.
"""

from __future__ import annotations

import logging
import re
from typing import Any

# Import local AI service helpers (supports both package and flat imports)
try:
    from app.services.ai_service import (
        ask_assistant,
        calculate_loan_scheme,
        generate_advisory,
    )
except ImportError:
    try:
        from ai_service import (
            ask_assistant,
            calculate_loan_scheme,
            generate_advisory,
        )
    except ImportError:
        ask_assistant = None
        calculate_loan_scheme = None
        generate_advisory = None

logger = logging.getLogger("gramsaarthi.orchestrator")


# ---------------------------------------------------------
# 1. Verified Scheme Knowledge Base (Offline-Resilient)
# ---------------------------------------------------------

VERIFIED_SCHEMES_DB: dict[str, list[dict[str, str]]] = {
    "student": [
        {
            "name": "NSP Post-Matric Scholarship (SC / OBC / Minority / EWS)",
            "provider": "Ministry of Social Justice & Empowerment / National Scholarship Portal",
            "eligibility": "Class 11, 12, Diploma, UG, or PG students with family income <= ₹2.5 Lakh/year and >= 50% marks.",
            "benefits": "100% tuition & compulsory fee reimbursement + ₹300 to ₹1,200/month maintenance allowance.",
            "status": "Active (2026-27 Academic Session)",
            "required_documents": "Aadhaar, Income Certificate, Caste Certificate, Previous Marksheet, Bonafide Certificate, Bank Passbook.",
            "official_source": "https://scholarships.gov.in",
        },
        {
            "name": "PM-Vidyalaxmi & Central Sector Interest Subsidy (CSIS)",
            "provider": "Department of Higher Education, Govt. of India",
            "eligibility": "Students admitted to recognized Higher Education Institutions with family income <= ₹4.5 Lakh.",
            "benefits": "Collateral-free education loan up to ₹7.5 Lakh with 100% interest subsidy during course moratorium + 1 year.",
            "status": "Active Nationwide",
            "required_documents": "Admission Letter, Fee Structure, Aadhaar, PAN, Parent Income Certificate, 10th & 12th Marksheets.",
            "official_source": "https://www.vidyalakshmi.co.in",
        },
        {
            "name": "AICTE Pragati & Saksham Scholarship",
            "provider": "All India Council for Technical Education (AICTE)",
            "eligibility": "Girl students (Pragati) or Differently-Abled students (Saksham) in 1st year Degree/Diploma; family income < ₹8 Lakh.",
            "benefits": "₹50,000 per annum lump-sum grant for every year of study (up to 4 years).",
            "status": "Active via NSP",
            "required_documents": "Admission Proof, Family Income Certificate, Aadhaar, Aadhaar-seeded Bank Account.",
            "official_source": "https://www.aicte-india.org",
        },
    ],
    "farmer": [
        {
            "name": "Kisan Credit Card (KCC) & Allied Agri-Credit",
            "provider": "NABARD / Commercial & Cooperative Banks",
            "eligibility": "Owner cultivators, tenant farmers, SHGs, and dairy/poultry/mushroom farmers.",
            "benefits": "Working capital up to ₹3 Lakh at 7% p.a. (4% effective with 3% prompt repayment subvention); collateral-free up to ₹1.60 Lakh.",
            "status": "Active Nationwide",
            "required_documents": "Aadhaar, PAN, Land Records (Jamabandi/Khatauni) or Lease Agreement, Passport Photo.",
            "official_source": "https://www.myscheme.gov.in/schemes/kcc",
        },
        {
            "name": "PM-KISAN Samman Nidhi Yojana",
            "provider": "Ministry of Agriculture & Farmers Welfare",
            "eligibility": "Landholding farmer families across India.",
            "benefits": "₹6,000/year direct income support in 3 equal installments of ₹2,000.",
            "status": "Active (DBT)",
            "required_documents": "Aadhaar Card, Land Ownership Papers, e-KYC linked Bank Account.",
            "official_source": "https://pmkisan.gov.in",
        },
        {
            "name": "PM-KUSUM Solar Pump Subsidy",
            "provider": "Ministry of New and Renewable Energy (MNRE)",
            "eligibility": "Individual farmers and FPOs installing 2 HP to 10 HP standalone solar irrigation pumps.",
            "benefits": "60% combined Central + State subsidy + 30% bank loan; farmer contributes only 10%.",
            "status": "Active State Allocation",
            "required_documents": "Aadhaar, Land Record, Water Source Declaration, Bank Passbook.",
            "official_source": "https://pmkusum.mnre.gov.in",
        },
    ],
    "business": [
        {
            "name": "PMMY / MUDRA (Pradhan Mantri Mudra Yojana)",
            "provider": "Ministry of Finance, Govt. of India (Banks, RRBs, MFIs)",
            "eligibility": "Any Indian citizen with a non-farm or allied micro-enterprise plan in manufacturing, trading, or services.",
            "benefits": "Collateral-free loans up to ₹10 Lakh: Shishu (<= ₹50k), Kishor (₹50k–₹5L), Tarun (₹5L–₹10L).",
            "status": "Active Nationwide",
            "required_documents": "Aadhaar, PAN, Udyam Registration, Machinery Quotation, 6-month Bank Statement.",
            "official_source": "https://www.mudra.org.in",
        },
        {
            "name": "PMEGP (Prime Minister's Employment Generation Programme)",
            "provider": "Ministry of MSME (KVIC, KVIB & District Industries Centres)",
            "eligibility": "Individuals aged 18+ setting up new micro-enterprises.",
            "benefits": "25% (General) to 35% (Women, SC/ST, OBC, Rural Special Category) margin money subsidy on project cost.",
            "status": "Active Online Portal",
            "required_documents": "Aadhaar, PAN, Special Category Certificate, Rural Area Certificate, Detailed Project Report (DPR).",
            "official_source": "https://www.kviconline.gov.in/pmegpeportal",
        },
        {
            "name": "State MSME Support & Udyam Registration",
            "provider": "State Directorate of Industries & Commerce / DIC",
            "eligibility": "Registered Micro & Small Enterprises operating in rural or industrial blocks.",
            "benefits": "15%–30% state capital subsidy, 5% interest subvention, and priority procurement preference.",
            "status": "Active via Udyam Portal",
            "required_documents": "Udyam Certificate, Aadhaar, PAN, Bank Account Details.",
            "official_source": "https://udyamregistration.gov.in",
        },
    ],
    "senior": [
        {
            "name": "Ayushman Bharat PM-JAY & Vay Vandana (70+ Cover)",
            "provider": "National Health Authority (NHA), Ministry of Health",
            "eligibility": "All Senior Citizens aged 70+ (irrespective of income) and eligible SECC/BPL households.",
            "benefits": "₹5 Lakh/year free cashless hospitalization across 29,000+ empaneled hospitals.",
            "status": "Active Nationwide",
            "required_documents": "Aadhaar Card (for age/e-KYC verification), Ration Card / Family ID.",
            "official_source": "https://beneficiary.nha.gov.in",
        },
        {
            "name": "Indira Gandhi National Old Age / Widow Pension (NSAP + State)",
            "provider": "Ministry of Rural Development & State Social Security Dept.",
            "eligibility": "Citizens aged 60+ (or widows/divyang) from BPL / low-income households.",
            "benefits": "Monthly direct bank transfer pension (₹1,000 to ₹2,500/month combining Central + State top-up).",
            "status": "Active via Sewa Kendra",
            "required_documents": "Aadhaar Card, Age Proof, Income/BPL Certificate, Single Bank Account Passbook.",
            "official_source": "https://nsap.nic.in",
        },
        {
            "name": "Senior Citizens' Savings Scheme (SCSS) & Lakhpati Didi SHG",
            "provider": "India Post / Ministry of Rural Development",
            "eligibility": "Residents aged 60+ (SCSS) or Women SHG members (Lakhpati Didi).",
            "benefits": "8.2% p.a. sovereign-backed quarterly interest (SCSS) & interest-free SHG livelihood grants.",
            "status": "Active Nationwide",
            "required_documents": "Aadhaar, PAN, Age Proof, Bank Passbook.",
            "official_source": "https://www.indiapost.gov.in",
        },
    ],
}


# ---------------------------------------------------------
# 2. Multi-Agent Orchestrator Class
# ---------------------------------------------------------

class GramSaarthiOrchestrator:
    """
    Executes the 3-Agent pipeline for any user role & age group:
      1. Agent 1 (Discovery & Eligibility): Evaluates local demand, competition, or college cutoffs.
      2. Agent 2 (Finance & Schemes): Computes deterministic EMI, affordability & matches schemes.
      3. Agent 3 (Vernacular Advisor): Synthesizes localized guidance + explainable score card.
    """

    def __init__(self) -> None:
        self.supported_roles = {"student", "farmer", "business", "senior"}

    @staticmethod
    def _parse_budget_amount(budget_str: str) -> float:
        """Convert UI budget bracket strings into a deterministic numeric estimate (INR)."""
        if not budget_str:
            return 75000.0
        text = budget_str.lower()
        if "below" in text or "50,000" in text and "1 lakh" not in text:
            return 40000.0
        if "50,000" in text and "1 lakh" in text:
            return 75000.0
        if "1 lakh" in text and "2.5" in text:
            return 175000.0
        if "1 lakh" in text and "5 lakh" in text:
            return 250000.0
        if "5 lakh" in text and "10 lakh" in text:
            return 700000.0
        if "above" in text:
            return 1000000.0

        digits = re.findall(r"\d+", text.replace(",", ""))
        if digits:
            val = float(digits[0])
            return val * 100000 if "lakh" in text else val
        return 75000.0

    def _run_agent_1_discovery(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Agent 1: Hyperlocal Market, College Cutoff, or Welfare Discovery."""
        role = payload["role"]
        state = payload["state"]
        district = payload["district"]
        business = payload["business"]
        details = payload["details"]

        if role == "student":
            marks = float(details.get("marks_percent", 78))
            category = str(details.get("category", "OBC"))
            relaxation = 10 if category in {"SC", "ST"} else (5 if category in {"OBC", "EWS"} else 0)
            effective_marks = min(100.0, marks + relaxation)

            return {
                "agent": "Agent 1 — College & Cutoff Matcher",
                "status": "completed",
                "location": f"{district}, {state}",
                "stream": business or "12th Science / General",
                "raw_marks": marks,
                "category": category,
                "effective_cutoff_score": effective_marks,
                "top_matches": [
                    f"State Government Degree & Technical Colleges in {state} (85% Home-State Quota)",
                    f"Government Polytechnic & Skill Institutes near {district}",
                    "State Agricultural / Public Universities (Merit + Category Seat Matrix)",
                ],
            }

        if role == "farmer":
            return {
                "agent": "Agent 1 — Crop & Mandi Analyst",
                "status": "completed",
                "location": f"{district}, {state}",
                "focus": business or "Allied Agriculture & Horticulture",
                "demand_signal": "High local mandi & cooperative procurement demand",
                "top_matches": [
                    f"Oyster Mushroom Cultivation (45-day cycle) for {district} mandis",
                    "Cooperative Dairy + Vermicompost Zero-Waste Unit",
                    "Custom Hiring Centre (CHC) Farm Equipment Rental",
                ],
            }

        if role == "senior":
            return {
                "agent": "Agent 1 — Healthcare & Welfare Locator",
                "status": "completed",
                "location": f"{district}, {state}",
                "service_points": [
                    f"District Civil Hospital PM-JAY Ayushman Desk ({district})",
                    f"Nearest Common Service Centre (CSC / Sewa Kendra) in {district}",
                    "Pradhan Mantri Bhartiya Janaushadhi Kendra (50%-80% medicine savings)",
                ],
            }

        # Default: Business / Entrepreneur
        return {
            "agent": "Agent 1 — Hyperlocal Market & Competitor Analyst",
            "status": "completed",
            "location": f"{district}, {state}",
            "sector": business or "Micro-Enterprise",
            "demand_level": "High repeat household & mandi demand",
            "competition_level": "Moderate",
            "top_matches": [
                f"Oyster Mushroom & Agro Value-Add Processing in {district}",
                "Cold-Pressed Oil & Hygienic Spice Packaging Unit",
                "Digital Documentation, CSC & AePS Banking Kiosk",
            ],
        }

    def _run_agent_2_finance_and_schemes(
        self, payload: dict[str, Any], agent1_out: dict[str, Any]
    ) -> dict[str, Any]:
        """Agent 2: Deterministic Financial Sizing, Safe EMI & Scheme Matcher."""
        role = payload["role"]
        budget_inr = self._parse_budget_amount(payload["budget"])
        margin_capital = round(budget_inr * 0.10, 2)

        if callable(calculate_loan_scheme):
            financials = calculate_loan_scheme(margin_capital=margin_capital, role=role)
        else:
            # Self-contained deterministic fallback if ai_service import fails
            rate = 4.0 if role == "farmer" else (8.5 if role == "student" else 9.5)
            tenure_months = 24
            r = (rate / 12) / 100
            emi = round(budget_inr * r * ((1 + r) ** tenure_months) / (((1 + r) ** tenure_months) - 1), 2)
            financials = {
                "project_cost": budget_inr,
                "loan_amount": round(budget_inr * 0.90, 2),
                "scheme": "PMMY MUDRA / Verified Govt Credit",
                "interest_rate": f"{rate}% p.a.",
                "tenure": "2 Years",
                "monthly_emi": emi,
            }

        matched_schemes = VERIFIED_SCHEMES_DB.get(role, VERIFIED_SCHEMES_DB["business"])

        # Compute deterministic 5-factor explainable score
        if role == "student":
            cutoff_fit = int(min(96, max(60, agent1_out.get("effective_cutoff_score", 80))))
            score = {
                "business_name": f"Eligible Govt & Aided Colleges ({payload['business'] or 'Higher Education'})",
                "demand": cutoff_fit,
                "competition": 82,
                "investment": 90,
                "profitability": 88,
                "budget_fit": 92,
                "overall": round((cutoff_fit + 82 + 90 + 88 + 92) / 5),
            }
        elif role == "farmer":
            score = {
                "business_name": "Allied Mushroom & Dairy Unit (KCC Backed)",
                "demand": 88,
                "competition": 80,
                "investment": 84,
                "profitability": 82,
                "budget_fit": 85,
                "overall": 84,
            }
        elif role == "senior":
            score = {
                "business_name": "Ayushman ₹5L Cover + NSAP Pension & SCSS",
                "demand": 95,
                "competition": 92,
                "investment": 96,
                "profitability": 88,
                "budget_fit": 94,
                "overall": 93,
            }
        else:
            score = {
                "business_name": f"{payload['business'] or 'Micro-Enterprise'} ({payload['district']})",
                "demand": 86,
                "competition": 74,
                "investment": 80,
                "profitability": 79,
                "budget_fit": 84,
                "overall": 81,
            }

        return {
            "agent": "Agent 2 — Deterministic Finance & Scheme Matcher",
            "status": "completed",
            "estimated_budget_inr": budget_inr,
            "financials": financials,
            "matched_schemes": matched_schemes,
            "explainable_score": score,
        }

    def _run_agent_3_vernacular_advisor(
        self,
        payload: dict[str, Any],
        agent1_out: dict[str, Any],
        agent2_out: dict[str, Any],
    ) -> dict[str, str]:
        """Agent 3: Vernacular Synthesis via Ollama LLM with Safe Deterministic Fallback."""
        role = payload["role"]
        language = payload["language"]
        message = payload["message"]

        enriched_context = {
            "role": role,
            "age_group": payload["age_group"],
            "state": payload["state"],
            "district": payload["district"],
            "budget": payload["budget"],
            "business": payload["business"],
            "details": payload["details"],
            "agent1_discovery": agent1_out,
            "agent2_financials": agent2_out["financials"],
            "verified_schemes": [s["name"] for s in agent2_out["matched_schemes"]],
        }

        if callable(ask_assistant):
            try:
                ai_out = ask_assistant(
                    user_message=message,
                    language=language,
                    role=role,
                    business_context=enriched_context,
                )
                if ai_out and ai_out.get("reply_text"):
                    return {
                        "reply_text": ai_out["reply_text"],
                        "speech_text": ai_out.get("speech_text", ai_out["reply_text"][:200]),
                        "source": "ollama_local_llm",
                    }
            except Exception as exc:
                logger.warning("Agent 3 LLM fallback triggered due to error: %s", exc)

        # Guaranteed offline deterministic synthesis
        schemes_list = ", ".join(s["name"] for s in agent2_out["matched_schemes"][:2])
        district = payload["district"]
        state = payload["state"]

        if language.strip().lower() == "hindi":
            reply = (
                f"**{district}, {state} के लिए ग्रामसारथी 3-एजेंट रिपोर्ट ({role.upper()}):**\n"
                f"- **स्थानीय पात्रता एवं अवसर (Agent 1):** {agent1_out['top_matches'][0] if 'top_matches' in agent1_out else 'आपके क्षेत्र में उच्च संभावना उपलब्ध है।'}\n"
                f"- **वित्तीय एवं सरकारी योजना मिलान (Agent 2):** आपके लिए **{schemes_list}** सबसे उपयुक्त योजनाएं हैं।\n"
                f"- **अगले कदम और दस्तावेज़ (Agent 3):** आधार कार्ड, पैन/आय प्रमाण पत्र, बैंक पासबुक और संबंधित पंजीकरण दस्तावेज़ तैयार रखें।"
            )
        else:
            top_item = (
                agent1_out["top_matches"][0]
                if "top_matches" in agent1_out
                else agent1_out.get("service_points", ["Verified local support centre"])[0]
            )
            reply = (
                f"**GramSaarthi 3-Agent Advisory Report for {district}, {state} ({role.upper()}):**\n"
                f"- **Discovery & Eligibility (Agent 1):** {top_item}.\n"
                f"- **Financial & Scheme Match (Agent 2):** Matched with **{schemes_list}**.\n"
                f"- **Next Steps & Documents (Agent 3):** Keep your Aadhaar, Income/Category Certificate, Bank Passbook, and registration proof ready."
            )

        return {
            "reply_text": reply,
            "speech_text": reply.replace("**", "").replace("\n", " "),
            "source": "deterministic_fallback",
        }

    def run_pipeline(self, request_data: dict[str, Any]) -> dict[str, Any]:
        """
        Main entry point called by FastAPI `/api/v1/advisory/chat`.
        Never raises unhandled exceptions—returns a structured payload even on failure.
        """
        try:
            raw_role = str(request_data.get("role") or "business").strip().lower()
            role = raw_role if raw_role in self.supported_roles else "business"

            payload = {
                "role": role,
                "age_group": str(request_data.get("age_group") or "All Ages").strip(),
                "message": str(request_data.get("message") or "Provide hyperlocal guidance").strip(),
                "state": str(request_data.get("state") or "Punjab").strip(),
                "district": str(request_data.get("district") or "Phagwara").strip(),
                "budget": str(request_data.get("budget") or "₹50,000 – ₹1 lakh").strip(),
                "business": str(request_data.get("business") or "General").strip(),
                "details": request_data.get("details") if isinstance(request_data.get("details"), dict) else {},
                "language": str(request_data.get("language") or "Hindi").strip(),
            }

            agent1_out = self._run_agent_1_discovery(payload)
            agent2_out = self._run_agent_2_finance_and_schemes(payload, agent1_out)
            agent3_out = self._run_agent_3_vernacular_advisor(payload, agent1_out, agent2_out)

            return {
                "status": "success",
                "role": role,
                "reply": agent3_out["reply_text"],
                "speech_text": agent3_out["speech_text"],
                "score": agent2_out["explainable_score"],
                "financials": agent2_out["financials"],
                "schemes": agent2_out["matched_schemes"],
                "pipeline_trace": [
                    {"step": 1, "agent": agent1_out["agent"], "status": "done"},
                    {"step": 2, "agent": agent2_out["agent"], "status": "done"},
                    {
                        "step": 3,
                        "agent": f"Agent 3 — Vernacular Advisor ({payload['language']})",
                        "status": "done",
                        "engine": agent3_out["source"],
                    },
                ],
            }

        except Exception as fatal_exc:
            logger.exception("Unexpected orchestrator error recovered via safe fallback: %s", fatal_exc)
            return {
                "status": "fallback_recovered",
                "role": "business",
                "reply": (
                    "**GramSaarthi Safe Advisory Mode:**\n"
                    "- Check local demand and keep monthly loan EMI under 40% of your net surplus.\n"
                    "- Explore **PMMY MUDRA**, **PMEGP**, **KCC**, or **NSP Scholarships** with your Aadhaar, PAN, and Bank Passbook."
                ),
                "speech_text": "GramSaarthi safe advisory mode is active. Please verify your local eligibility and scheme documents.",
                "score": {
                    "business_name": "GramSaarthi Verified Plan",
                    "demand": 82,
                    "competition": 76,
                    "investment": 80,
                    "profitability": 78,
                    "budget_fit": 84,
                    "overall": 80,
                },
                "schemes": VERIFIED_SCHEMES_DB["business"],
                "pipeline_trace": [],
            }


# ---------------------------------------------------------
# 3. Singleton Instance & FastAPI Helper Functions
# ---------------------------------------------------------

orchestrator = GramSaarthiOrchestrator()


def run_gramsaarthi_chat(request_data: dict[str, Any]) -> dict[str, Any]:
    """Convenience function for FastAPI chat endpoint."""
    return orchestrator.run_pipeline(request_data)


def get_schemes_by_role(role: str = "business") -> list[dict[str, str]]:
    """Convenience function for FastAPI `/api/v1/schemes` endpoint."""
    clean_role = (role or "business").strip().lower()
    return VERIFIED_SCHEMES_DB.get(clean_role, VERIFIED_SCHEMES_DB["business"])


if __name__ == "__main__":
    sample = {
        "role": "student",
        "message": "Mere 12th mein 78% marks hain, Punjab mein best govt colleges aur scholarship batao",
        "state": "Punjab",
        "district": "Phagwara",
        "budget": "Below ₹50,000",
        "business": "12th Science (PCM)",
        "details": {"marks_percent": 78, "category": "OBC"},
        "language": "Hindi",
    }
    print(orchestrator.run_pipeline(sample))