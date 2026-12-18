import re
SRC="/home/bjarkek/Documents/thesis/thesis/Chapters/5.ExperimentalSetup.tex"
DST="/home/bjarkek/Documents/thesis/thesis/Chapters/5.ExperimentalSetup_tmp.tex"
raw=open(SRC,encoding="utf-8").read().split("\n")
assert len(raw)==590 and raw[588]=="\\end{document}", (len(raw), raw[588])
def L(a,b): return "\n".join(raw[a-1:b])
def sub(t,o,n):
    assert t.count(o)==1,(t.count(o),o[:70]); return t.replace(o,n)
def tag(s): return f"% [A265] {s}\n"

head = L(1,4)+"\n\n"+L(10,13)+"\n"+tag("pass 1 of the rewrite of the setup, only reordering, splitting long paragraphs and cutting one repeat. The wording is unchanged except where a comment says so. The old MOCK-UP comment and the unused \\mockup are gone")+"\n"

opening = L(16,27)
opening = sub(opening,"This chapter also states the factors, the instances, how\nthe three learned controllers are trained, the measures and the order in which a\ncondition is measured.",
 "This chapter also states the factors, the warehouses and the orders, the load, how\nthe three learned controllers are trained, the measures and how a condition is judged.\n% [A265] the list follows the new order of the sections")

# 6.1 the comparisons
fac = L(30,51)
fac = sub(fac,"order of choosing or the credit (Table~\\ref{tab:controllers}). % [A245]\nToken Passing (Section","order of choosing or the credit (Table~\\ref{tab:controllers}). % [A245]\n\nToken Passing (Section")
mapping = L(473,491)
mapping = sub(mapping," RQ3 plays the learned"," \n\nRQ3 plays the learned") if False else mapping
# split mapping into one paragraph per question, mid-line starts handled by string edits
mapping = sub(mapping,"Crowding and standing-still time are read alongside. RQ3 plays the learned","Crowding and standing-still time are read alongside.\n\nRQ3 plays the learned")
mapping = sub(mapping,"not as part of it. RQ4 compares the decentralised","not as part of it.\n\nRQ4 compares the decentralised")
mapping = sub(mapping,"storage under each\ncontroller. It asks how large","storage under each\ncontroller. It asks how large")
# blank line before RQ2 (it starts a line)
mapping = sub(mapping,"\nRQ2 compares congestion-aware storage","\n\nRQ2 compares congestion-aware storage")
# RQ1 starts mid paragraph after "behind, it is compared on its served share." keep as the paragraph that introduces the rule, then RQ1 on its own
mapping = sub(mapping,"behind, it is compared on its served share. RQ1 compares fixed and demand","behind, it is compared on its served share.\n\nRQ1 compares fixed and demand")
tab = L(52,69)
tab = tab.replace("\\begin{tabular}{lll}","\\begin{tabular}{ll}").replace("Factor & Values & Research question \\\\","Factor & Values \\\\")
tab = re.sub(r" & RQ\d(?:, RQ\d)* \\\\",lambda m:" \\\\",tab)
tab = re.sub(r" & \\\\ %",lambda m:" \\\\ %",tab)
assert "RQ" not in tab, tab
sec1 = "\\section{Factors and design} % [A187] new subsection, the paragraphs keep their text\n"+fac+"\n\n"+tag("the column Research question is cut from the table (author), the mapping of the questions is not part of the setup")+tab+"\n"

# 6.2 warehouses and orders
wo = L(71,160)
wo = sub(wo,"to $1/(r+1)$. Each seed splits","to $1/(r+1)$.\n\nEach seed splits")
wo = sub(wo,"how often SKUs are ordered. Drawing the workstation","how often SKUs are ordered.\n\nDrawing the workstation")
sec2 = wo+"\n\n"+L(182,188)+"\n"

# 6.3 load and starting stock
sec3 = "\\section{The load and the starting stock} % [A265] new heading, the load comes first, the starting stock moved here from The warehouses and the orders\n"+L(191,198)+"\n\n"+L(161,180)+"\n"

# 6.4 training
tr = L(200,245)
tr = sub(tr,"policies for every fleet size did not fit the time and compute available. % [A142]\nThe policies trained at 16 agents","policies for every fleet size did not fit the time and compute available. % [A142]\n\nThe policies trained at 16 agents")
for p in ["\\paragraph{No stop on jams.}","\\paragraph{Two stages.}","\\paragraph{Twelve policies and the test of scale.}","\\paragraph{The checkpoint.}","\\paragraph{Values.}"]:
    assert tr.count(p)==1
    tr = tr.replace(p,"\n"+p)
sec4 = tr+"\n"

# 6.5 what is measured
sec5 = ("\\section{What is measured} % [A187]\n"+L(248,258)+"\n\n"
        + tag("the table of the measures moved up from the end of the section, so that the reader meets the list first")
        + sub(L(338,342),"Table~\\ref{tab:measures} sums up the measures.","Table~\\ref{tab:measures} lists the measures.")+"\n\n"+L(344,367)+"\n\n"
        + L(259,321)+"\n\n"
        + tag("Stalls and Locks moved here from How a condition is judged, they are measures of a jam. They point to the keep-up check, which comes after")
        + L(510,536)+"\n\n"
        + L(323,336)+"\n")

# 6.6 judged
runplan = L(546,546)+"\nIt sets the load at each size and shows that each warehouse can be served, and its gain at the other sizes is reported as that check, not as an answer to RQ3.\n% [A265] moved here from the cut mapping of the questions to comparisons, the first half of the sentence is changed to fit\nTwenty seeds give an interval on Token % [A142]\n"+L(550,550)
gain = L(438,471)
gain = sub(gain,"is read on the served share, as the mapping below says.","is read on the served share, because no gain is formed for the learned controllers at the other sizes (Factors).\n% [A265] the mapping of the questions to comparisons is cut from the setup (author), this sentence now says the reason itself")
sec6 = ("\\section{How a condition is judged} % [A187]\n"
        + tag("Measuring a condition moved to the start of the section, it sets out the order of the steps that follow")
        + L(493,503)+"\n\n"+L(370,436)+"\n\n"+gain+"\n\n"
        + L(505,508)+"\n\n"+L(538,544)+"\n\n"
        + tag("the sentence on the load sweep of Token Passing is cut, The load and Factors say it")
        + runplan.replace("\\paragraph{Run plan.}","\\paragraph{Run plan.}",1)+"\n")

sec7 = tag("the section What was expected is cut (author), the hypotheses are not needed. The text is in MOVES_A265.md")
out = head+opening+"\n"+sec1+"\n"+sec2+"\n"+sec3+"\n"+sec4+"\n"+sec5+"\n"+sec6+"\n"+sec7+"\n\\end{document}\n"
open(DST,"w",encoding="utf-8").write(out)
print("ok",len(out.split("\n")))
