"""مولّد تلقائياً — مكتبة freqsap لـ APL.

مكتبة freqsap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية freqsap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREQSAP_FUNCS = {
    "فريقساب_اكسيسيون_اكسيسيون": "freqsap.accession.Accession",
    "فريقساب_اكسيسيون_اكسيسيون_فاليد": "freqsap.accession.Accession.valid",
    "فريقساب_اليل_اليل": "freqsap.allele.Allele",
    "فريقساب_بروتين_بروتين": "freqsap.protein.Protein",
    "فريقساب_دبسنب_DBSNP": "freqsap.dbsnp.DBSNP",
    "فريقساب_دبسنب_DBSNP_افيلابل": "freqsap.dbsnp.DBSNP.available",
    "فريقساب_دبسنب_DBSNP_جلب": "freqsap.dbsnp.DBSNP.get",
    "فريقساب_ريبورت_بوبولاتيون_صفّي": "freqsap.report.PopulationFilter",
    "فريقساب_ريبورت_بوبولاتيون_صفّي_ابلي": "freqsap.report.PopulationFilter.apply",
    "فريقساب_ريبورت_ريفيرينك_SNP_ريبورت": "freqsap.report.ReferenceSNPReport",
    "فريقساب_ريبورت_ريفيرينك_SNP_ريبورت_روس": "freqsap.report.ReferenceSNPReport.rows",
    "فريقساب_ريبورت_ريفيرينك_SNP_ريبورت_هيدير": "freqsap.report.ReferenceSNPReport.header",
    "فريقساب_ستودي_ستودي": "freqsap.study.Study",
    "فريقساب_ستودي_ستودي_رو": "freqsap.study.Study.row",
    "فريقساب_ستودي_ستودي_هيدير": "freqsap.study.Study.header",
    "فريقساب_فارياتيون_فارياتيون": "freqsap.variation.Variation",
    "فريقساب_فارياتيون_فارياتيون_فاليد": "freqsap.variation.Variation.valid",
    "فريقساب_ونيبروت_وني_بروت": "freqsap.uniprot.UniProt",
    "فريقساب_ونيبروت_وني_بروت_افيلابل": "freqsap.uniprot.UniProt.available",
    "فريقساب_ونيبروت_وني_بروت_بارس": "freqsap.uniprot.UniProt.parse",
    "فريقساب_ونيبروت_وني_بروت_جلب": "freqsap.uniprot.UniProt.get",
    "فريقساب_ونيبروت_وني_بروت_ريكويست": "freqsap.uniprot.UniProt.request",
    "فريقساب_ونيبروت_وني_بروت_كويري": "freqsap.uniprot.UniProt.query",
    "فريقساب_ونيبروت_وني_بروت_هل_دبسنب": "freqsap.uniprot.UniProt.is_dbsnp",
    "فريقساب_يبي_EBI": "freqsap.ebi.EBI",
    "فريقساب_يبي_EBI_افيلابل": "freqsap.ebi.EBI.available",
    "فريقساب_يبي_EBI_جلب": "freqsap.ebi.EBI.get",
    "فريقساب_يكسيبتيونس_اكسيسيون_نوت_فاوند_خطأ": "freqsap.exceptions.AccessionNotFoundError",
    "فريقساب_ينتيرفاسيس_بروتين_فاريانت_API": "freqsap.interfaces.ProteinVariantAPI",
    "فريقساب_ينتيرفاسيس_بروتين_فاريانت_API_افيلابل": "freqsap.interfaces.ProteinVariantAPI.available",
    "فريقساب_ينتيرفاسيس_بروتين_فاريانت_API_جلب": "freqsap.interfaces.ProteinVariantAPI.get",
    "فريقساب_ينتيرفاسيس_فاريانت_فريكوينسي_API": "freqsap.interfaces.VariantFrequencyAPI",
    "فريقساب_ينتيرفاسيس_فاريانت_فريكوينسي_API_افيلابل": "freqsap.interfaces.VariantFrequencyAPI.available",
    "فريقساب_ينتيرفاسيس_فاريانت_فريكوينسي_API_جلب": "freqsap.interfaces.VariantFrequencyAPI.get",
}

FREQSAP_CONSTS = {
}

IMPORT_MODULES = ['freqsap', 'freqsap.accession', 'freqsap.allele', 'freqsap.dbsnp', 'freqsap.ebi', 'freqsap.exceptions', 'freqsap.interfaces', 'freqsap.protein', 'freqsap.report', 'freqsap.study', 'freqsap.uniprot', 'freqsap.variation']
IMPORT_CHECK = r"(?<![\w.])(?:freqsap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREQSAP_HELP = [
    "# freqsap - مكتبة freqsap للغة APL",
]

_FREQSAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _freqsap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREQSAP_CONSTS:
        return FREQSAP_CONSTS[word]
    if word in FREQSAP_FUNCS:
        return FREQSAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREQSAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREQSAP_TOKEN.sub(_freqsap_replace, text)
