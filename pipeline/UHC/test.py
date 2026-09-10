import re
test = """Chen et al. (2022) conducted a retrospective study to investigate and analyze the clearance effects of desensitization
therapy on HLA antibodies to provide a reference for the formulation of clinical desensitization therapy regimens. Twenty -
seven individual recipients of kidney transplants who received preoperative/postoperative desensitization therapy based
on Protein A immunoadsorption (PA-IA) therapy in combination with drug therapy were enrolled. The pre-treatment mean
fluorescence intensity (MFI) of 1,324 human leukocyte antigen (HLA) antibody specificities (MFI > 2,000) and the post-
treatment MFI of the corresponding antibody specificities (after one, four, seven, and 10 sessions) were recorded to
analyze the changes in antibody level reduction for the different antibody classes and MFI ranges. After 10 sessions of
PA-IA therapy, the MFI of class I antibodies decreased from 8,298.56 to 3,196.15 (reduction of 66.80%), while the MFI of
class II antibodies decreased from 13,521.09 to 2,773.29 (reduction of 71.14%). The pre-treatment level of class II
antibodies was significantly higher than that of class I antibodies (p < 0.001), whereas the post-treatment levels of class I
and II antibodies were comparable (p > 0.05). The clearance effects of PA-IA therapy were greater for strongly positive
(MFI > 10,000) class II antibodies than for strongly positive class I antibodies, showing a reduction of 62.59% (25.17% to
91.04%) and 45.13% (32.70% to 73.94%), respectively (p = 0.015). The removal efficacy of PA-IA for HLA antibodies was
confirmed. The removal efficacy of class II antibodies on PA-IA was not inferior to that of class I. Under an adequate
number of treatment sessions, the clearance effect of PA-IA therapy for strongly positive class II antibodies may be
greater than that for strongly positive class I antibodies. Following a thorough analysis of the differences in antibody
clearance among different classes, initial MFI subgroups, and different treatment phases, findings confirmed the
clearance effects of PA-IA on HLA antibodies. The authors concluded that the findings imply that desensitization therapy
based on PA-IA is clinically effective in ensuring the successful completion of kidney transplantation and the stable
recovery of postoperative renal allograft function. The conclusions of these previous studies are subject to limitations due
to their small HLA antibody-specific sample size, an insufficient number of groups, or the inadequate number of
treatments. Future prospective and control trials are required to validate the above conclusions.
Boonpheng et al. (2021) conducted a systematic review and meta-analysis to explore the effectiveness of rituximab with
or without plasmapheresis compared with plasmapheresis alone, for the prevention of recurrent focal segmental
glomerulosclerosis (FSGS) after kidney transplantation. The analysis included 11 studies, which focused on a total of 399
kidney transplant recipients with FSGS, and the use of rituximab with or without plasmapheresis was evaluated.
Additionally, the analysis included 13 studies, with a total of 571 kidney transplant recipients with FSGS, and
plasmapheresis alone was evaluated. The authors identified no significant difference in recurrence between the group that
received rituximab (with or without plasmapheresis) and the standard treatment group, with a pooled risk ratio of 0.82
(95% CI: 0.47-1.45, I² = 65%). Similarly, plasmapheresis alone was not associated with any significant difference in FSGS
recurrence when compared with no plasmapheresis; the pooled risk ratio was 0.85 (95% CI: 0.60-1.21, I² = 23%). The
Apheresis
Page 7 of 28
UnitedHealthcare Community Plan Medical Policy
Effective 12/01/2025
Proprietary Information of UnitedHealthcare. Copyright 2025 United HealthCare Services, Inc.authors concluded that the use of rituximab with or without plasmapheresis, or plasmapheresis alone, is not associated
with a lower risk of FSGS recurrence after kidney transplantation. Limitations included the observational design, small
sample size, the lack of standardization regarding treatment regimen, and the eligibility criteria were heterogenous.
Furthermore, the relatively wide confidence interval did not exclude the possibility of a clinically significant benefit or harm.
In a single-center retrospective study, Campise et al. (2019) evaluated their experience with prophylactic and therapeutic
plasmapheresis in a cohort of 21 individual recipients of deceased-donor kidney transplant with primary focal segmental
glomerulosclerosis (FSGS). The authors analyzed ten patients who received post-transplant prophylactic plasmapheresis
only with eleven who received both pre- and post-transplant prophylactic plasmapheresis. They also compared these
groups to a historical control group of transplant recipients with FSGS who did not receive plasmapheresis prophylaxis.
The authors observed that response to treatment was only seen in patients who received a more intensive prophylactic
plasmapheresis regimen and that half of the recipients with FSGS recurrence did not respond to plasmapheresis and
developed graft failure, a quarter of the recipients showed complete response and the remaining 25% became
plasmapheresis dependent. While therapeutic plasmapheresis is still a valid treatment option for first-line treatment of
relapsing FSGS, the authors concluded that there is no benefit from prophylactic plasmapheresis in deceased -donor
kidney transplant recipients with FSGS and recommended that prospective randomized trials comparing alternative
preemptive strategies be done. They acknowledged the limitations of this study including the retrospective design, the
small, homogeneous sample size, and the differences in follow-up between the treatment groups.
Montgomery et al. (2011a) used a protocol that included plasmapheresis and the administration of low-dose IVIG to
desensitize 211 patients sensitized to HLA who underwent live-donor renal transplantation (treatment group). The rates of
death were compared between the group undergoing desensitization treatment and 2 carefully matched control groups of
patients on a waiting list for kidney transplantation who continued to undergo dialysis (dialysis-only group) or who
underwent either dialysis or HLA-compatible transplantation (dialysis-or-transplantation group). In the treatment group,
Kaplan-Meier estimates of patient survival were 90.6% at 1 year, 85.7% at 3 years, 80.6% at 5 years, and 80.6% at 8
years, as compared with rates of 91.1%, 67.2%, 51.5%, and 30.5%, respectively, for patients in the dialysis-only group
and rates of 93.1%, 77.0%, 65.6%, and 49.1%, respectively, for patients in the dialysis-or-transplantation group. The
authors concluded that live-donor transplantation after desensitization provided a significant survival benefit for patients
with HLA sensitization, as compared with waiting for a compatible organ. By 8 years, this survival advantage more than
doubled. According to the authors, plasmapheresis does not result in a durable reduction in HLA antibody unless the
patient undergoes transplantation within several days after the last treatment. This factor accounts for the paucity of
reports of protocols that use plasmapheresis to desensitize patients who are on the waiting list for a transplan t from a
deceased donor.
Meng et al. (2009) determined the percentage of panel reactivity and specificity of anti-HLA immunoglobulin (IgG)
antibodies in 73 presensitized renal allograft recipients who underwent cadaveric renal transplantation compared with 81
unsensitized recipients who received cadaveric renal transplantation (control group). Sensitized patients had higher rates
of graft rejection and graft loss. A total of 20 out of the 73 patients received pre-transplantation plasmapheresis (PP)
and/or Immunoadsorption (IA) and of these, 10 achieved negative panel reactive antibodies (PRAs). Graft rejection rate
was 18% in unsensitized group, 41% in non-PP and/or IA sensitized group, and 20% in PP and/or IA sensitized group.
Graft loss rate was 5% in unsensitized group, 21% in non-PP and/or IA sensitized group, and 15% in PP and/or IA
sensitized group (20% positive PRA at transplant and 10% negative PRA at transplant). The authors concluded that pre -
transplant PRA preparations might improve the access of presensitized patients to renal donors."""

chunks=[]
chunk= ""
OVERLAP=300
MAX_SIZE=1000
sentences = re.split(r'(?<=[.!?])\s+', test)

for sentence in sentences:

    sentence=sentence.strip()
    if not sentence:
        continue
    if len(chunk+sentence)>MAX_SIZE:
        if chunk:
            chunks.append(chunk)
            overlap = chunk[-OVERLAP:]
            chunk = overlap + " " + sentence
        else:
            chunk = sentence

    else:
        if chunk:
            chunk = chunk + " " + sentence
        else:
            chunk=sentence
if chunk:
    chunks.append(chunk)
    #chunk+=". "
#print(chunks)

with open("/home/boston/Projects/PDF_structure/pipeline/UHC/test.txt","w") as f:
    for item in chunks:
        f.write(item)
        f.write("\n\n")