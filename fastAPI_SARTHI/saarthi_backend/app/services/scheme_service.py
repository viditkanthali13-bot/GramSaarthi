from app.schemas.scheme import SchemeRequest

# Official government sources verified against current Government of India/KVIC pages.
SCHEMES = [
    {
        "name": "PMMY / MUDRA",
        "provider": "Department of Financial Services, Ministry of Finance, Government of India",
        "status": "May Be Relevant",
        "benefit": "Collateral-free institutional credit for eligible micro enterprises. Current categories include Shishu, Kishore, Tarun and Tarun Plus.",
        "why": "May be relevant for eligible micro-enterprises seeking business credit.",
        "reason": "May be relevant for eligible micro-enterprises seeking business credit.",
        "eligibility": "Eligibility and lending terms depend on the applicant, business activity and participating lending institution.",
        "benefits": "Collateral-free institutional credit for eligible micro enterprises.",
        "description": "Pradhan Mantri MUDRA Yojana (PMMY) is a Government of India scheme for access to institutional collateral-free credit for micro enterprises.",
        "required_documents": "Documents and lending requirements are determined by the participating lender. Check the official scheme page for current details.",
        "official_source": "https://financialservices.gov.in/pradhan-mantri-mudra-yojana-pmmy",
        "source": "https://financialservices.gov.in/pradhan-mantri-mudra-yojana-pmmy",
    },
    {
        "name": "PMEGP",
        "provider": "Khadi and Village Industries Commission (KVIC), Ministry of MSME, Government of India",
        "status": "Check Eligibility",
        "benefit": "Credit-linked support for eligible micro-enterprise projects under the PMEGP programme.",
        "why": "Relevant for eligible applicants planning to establish or expand a qualifying micro enterprise.",
        "reason": "Relevant for eligible applicants planning to establish or expand a qualifying micro enterprise.",
        "eligibility": "Eligibility depends on the applicant, proposed project and applicable PMEGP guidelines.",
        "benefits": "Credit-linked support for eligible micro-enterprise projects.",
        "description": "PMEGP is a Government of India credit-linked programme implemented through KVIC and related agencies.",
        "required_documents": "Check the official PMEGP portal for the latest application and document requirements.",
        "official_source": "https://www.kviconline.gov.in/pmegpeportal/pmegphome/index.jsp",
        "source": "https://www.kviconline.gov.in/pmegpeportal/pmegphome/index.jsp",
    },
    {
        "name": "Stand-Up India",
        "provider": "Department of Financial Services, Ministry of Finance, Government of India",
        "status": "Historical Scheme / Check Current Government Update",
        "benefit": "The Stand-Up India scheme provided bank loans for eligible greenfield enterprises promoted by women and SC/ST entrepreneurs.",
        "why": "The official DFS page documents the scheme, but states that the Stand-Up India scheme period was up to 31 March 2025 and refers to a new scheme announced for FY 2025-26.",
        "reason": "The official DFS page documents the scheme, but states that the Stand-Up India scheme period was up to 31 March 2025 and refers to a new scheme announced for FY 2025-26.",
        "eligibility": "Refer to the latest Department of Financial Services update before treating this as a currently open scheme.",
        "benefits": "The historical scheme provided composite loans between Rs.10 lakh and Rs.1 crore for eligible greenfield enterprises.",
        "description": "Stand-Up India was launched in 2016 to promote entrepreneurship among women and SC/ST entrepreneurs.",
        "required_documents": "Check the latest Department of Financial Services update before applying.",
        "official_source": "https://financialservices.gov.in/stand-india-scheme-supi",
        "source": "https://financialservices.gov.in/stand-india-scheme-supi",
    },
]


def list_schemes():
    return SCHEMES


def recommend_schemes(data: SchemeRequest):
    return {"schemes": SCHEMES}
