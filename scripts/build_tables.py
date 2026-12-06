from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
read = lambda name: pd.read_csv(P / name, keep_default_na=False)
ledger = read("r3_pass1_ledger.csv")
for _, d in read("r3_pass2_decisions.csv").iterrows():
    m = ledger["OpenAlex ID"] == d["OpenAlex ID"]
    assert m.sum() == 1 and ledger.loc[m, "Status"].iloc[0] == "Not individually screened"
    ledger.loc[m, ["Stage", "Status", "Reason", "Priority flag", "Priority score"]] = ["R3 " + d["Evidence basis"], d["Status"], d["Reason"], "", ""]
ledger.to_csv(P / "screening_ledger.csv", index=False)
prior = read("r2_screening_log.csv")
prior = prior[prior["Status"] == "Provisional inclusion"].copy().rename(columns={"Year (OpenAlex)":"Year"})
prior["Evidence basis"] = "R2 preliminary extraction; full-text confirmation pending"
extra1 = read("r3_pass1_extraction.csv"); extra1["Search route"] = "S2 R3 pass 1"
extra2 = read("r3_pass2_extraction.csv"); extra2["Search route"] = "S2 R3 pass 2"
corpus = pd.concat([prior, extra1, extra2], ignore_index=True, sort=False).fillna("")
assert not corpus["DOI"][corpus["DOI"] != ""].duplicated().any()
corpus.insert(0,"Study ID",[f"P{i:02d}" for i in range(1,len(corpus)+1)])
# Detailed R3 labels used in the report, recorded separately from broad groupings.
for _, row in read("r3_coding_details.csv").iterrows():
    m = corpus["Study ID"] == row["Study ID"]
    assert m.sum() == 1
    corpus.loc[m, ["Technical factor", "Method"]] = [row["Technical factor"], row["Method"]]
# P32 sample size confirmed in the publisher's Participants section and Results.
m = corpus["Study ID"] == "P32"
corpus.loc[m, "Participants"] = "30 pediatricians"
corpus.loc[m, "Evidence basis"] = "Abstract extraction; participant count verified in publisher full text (15 per group); other fields not systematically rechecked"
corpus.to_csv(P / "provisional_extraction.csv", index=False)
print(ledger.groupby(["Stage", "Status"]).size().to_string())
print("Provisional corpus:", len(corpus))
for col in ["Year", "Domain", "Factor group", "Method group"]:
    print("\n" + col); print(corpus[col].value_counts().to_string())
