Query: Transportation waiting time, air ambulance and nonemergency vehicle, one-half (1/2) hour 
increments Heart attack

S5  
S6  
S7  
S8  
S9  
S10  
S11  
S12

{
  "Query": {
    "Condition": "Heart attack",
    "CPT": "T2007",
    "Procedure_name": "Transportation waiting time, air ambulance and nonemergency vehicle, one-half (1/2) hour increments"
  },
  "Payer": "Cigna",
  "Prior auth required": "Unsure",
  "Policy Name": "ambulance-services-cs",
  "Referred Sections": [
    "Applicable Codes",
    "Description of Services",
    "Benefit Considerations",
    "Non-Emergency Ambulance (Ground and Air)",
    "Prior Authorization Requirements for Non-Emergency Ambulance (Ground and Air)",
    "Ground Ambulance",
    "Air Ambulance",
    "Coverage Limitations and Exclusions"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "Ambulance transportation must be the only safe method of transporting the member to the nearest hospital or other care facility because of the nature or severity of the illness or injury.",
      "Condition/Indication": "Heart attack or other illness/injury requiring ambulance transport",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Transportation by another mode is not covered when it would not endanger the member's health.",
      "Document required": "Member's diagnosis and chief complaint; current condition; comorbidities; current functional limitations; physician's reason for the requested transport method; any additional equipment or personnel required for transport.",
      "Source text": "Description of Services: Ambulance services are required when it is the only safe way to transport a member to the nearest hospital or other care facility due to the nature or severity of the injury or illness."
    },
    {
      "Criterion ID": "2",
      "Criterion": "For non-emergency ambulance transportation between facilities, the transport must meet at least one covered facility-to-facility indication.",
      "Condition/Indication": "Non-emergency ambulance transportation by ground or air",
      "Logic": "OR; at least one of the listed facility-to-facility indications must be met",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Where the member is traveling from, including facility name, contact name, and phone number; where the member is traveling to, including facility name, contact name, and phone number; description of the member's inpatient stay and progress, if applicable; physician's reason for requested transport method.",
      "Source text": "Non-Emergency Ambulance (Ground and Air): Coverage includes non-Emergency ambulance transportation between facilities only when the transport meets one of the listed indications."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The transport is from an out-of-network hospital to the closest network hospital when covered health care services are required.",
      "Condition/Indication": "Non-emergency transport between an out-of-network hospital and a network hospital",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Origin and destination facility names and contact information; documentation that the origin hospital is out of network; documentation that the destination is the closest network hospital; required covered health care services; physician's reason for transport method.",
      "Source text": "Non-Emergency Ambulance (Ground and Air): From an out-of-network hospital to the closest network hospital when Covered Health Care Services are required."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The transport is to the closest network hospital or facility that provides required covered health care services unavailable at the original hospital or facility.",
      "Condition/Indication": "Required covered services unavailable at the original facility",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Origin and destination facility names and contact information; description of the covered services required; documentation that the services were unavailable at the original facility; documentation that the destination is the closest network facility providing the required services; physician's reason for transport method.",
      "Source text": "Non-Emergency Ambulance (Ground and Air): To the closest network hospital or facility that provides the required Covered Health Care Services that were not available at the original hospital or facility."
    },
    {
      "Criterion ID": "5",
      "Criterion": "The transport is from a short-term acute care facility to the closest network LTAC, network inpatient rehabilitation facility, or other network sub-acute facility where the required covered health care services can be delivered.",
      "Condition/Indication": "Transfer from a short-term acute care facility",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Origin and destination facility names and contact information; documentation that the origin is a short-term acute care facility; documentation identifying the destination facility type; required covered health care services; description of inpatient stay and progress, if applicable; physician's reason for transport method.",
      "Source text": "Non-Emergency Ambulance (Ground and Air): From a Short-Term Acute Care Facility to the closest network Long-Term Acute Care Facility, network inpatient rehabilitation facility, or other network Sub-Acute Facility where the required Covered Health Care Services can be delivered."
    },
    {
      "Criterion ID": "6",
      "Criterion": "The ambulance provider must be properly licensed to perform the ambulance services rendered.",
      "Condition/Indication": "All ambulance services",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Services from providers that are not properly licensed are not eligible for coverage.",
      "Document required": "Licensed ambulance provider information and documentation of the services rendered.",
      "Source text": "Coverage Limitations and Exclusions: Ambulance services from providers that are not properly licensed to be performing the ambulance services rendered are not eligible for coverage."
    },
    {
      "Criterion ID": "7",
      "Criterion": "Prior authorization is required for non-emergency air ambulance transport.",
      "Condition/Indication": "Non-emergency air ambulance transport",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Certain plans may require prior authorization for non-emergency ground ambulance transport; federal, state, or contractual requirements may supersede the policy.",
      "Document required": "Date of service; ordering physician's name and phone number; physician's reason for requested transport method; member's diagnosis and chief complaint; current condition, comorbidities, and functional limitations; origin and destination facility information; additional equipment or personnel needed; air and land mileage; inpatient stay and progress, if applicable.",
      "Source text": "Prior Authorization Requirements for Non-Emergency Ambulance: Prior authorization is required for non-Emergency Air Ambulance transport. Certain plans may require prior authorization for non-Emergency ground ambulance transport."
    },
    {
      "Criterion ID": "8",
      "Criterion": "Transport documentation must identify the requested service, medical need, transport route, and resources required.",
      "Condition/Indication": "Prior authorization or medical review for the requested transport",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Date of service; ordering physician's name and phone number; physician's reason for requested transport method; additional equipment or personnel needed; member's diagnosis and chief complaint; current condition including comorbidities and functional limitations; description of inpatient stay and progress if applicable; origin facility name, contact name, and phone number; destination facility name, contact name, and phone number; mileage including air mileage and land mileage.",
      "Source text": "Requested documentation: Date of Service; ordering physician information; reason for requested transport method; equipment or personnel needed; diagnosis and chief complaint; current condition; inpatient stay and progress; origin and destination information; and air and land mileage."
    }
  ],
  "Non-Indications": [
    {
      "Non-Indication": "Air ambulance transportation that does not meet the covered indications in the applicable air ambulance criteria.",
      "Source text": "Coverage Limitations and Exclusions."
    },
    {
      "Non-Indication": "Ambulance transportation when another mode of transportation is appropriate and using another mode would not endanger the member's health.",
      "Source text": "Coverage Limitations and Exclusions."
    },
    {
      "Non-Indication": "Ambulance transportation for member convenience or miscellaneous reasons, including preference for a particular hospital or facility.",
      "Source text": "Coverage Limitations and Exclusions."
    },
    {
      "Non-Indication": "Transport for a routine service when the member is medically able to use another mode of transportation.",
      "Source text": "Coverage Limitations and Exclusions."
    },
    {
      "Non-Indication": "Ambulance services provided by a provider that is not properly licensed to perform the services rendered.",
      "Source text": "Coverage Limitations and Exclusions."
    }
  ],
  "Important criteria & exceptions": [
    "Prior authorization is required for non-emergency air ambulance transport.",
    "Prior authorization for non-emergency ground ambulance transport may depend on the member's plan.",
    "Federal, state, and contractual requirements may supersede the policy's coverage limitations and exclusions.",
    "The transport mode may be ground, air, or water, and is determined by the appropriate authorities, such as first responders or an emergency department physician.",
    "The policy identifies T2007 as transportation waiting time for air ambulance and non-emergency vehicle transport in one-half-hour increments; the supplied context does not provide a separate medical-necessity criterion specifically for waiting-time units."
  ]
}

Query: Arthroplasty, femoral condyles or tibial plateau(s), knee; with debridement and partial synovectomy Requires replacement of total knee

S9
S17
S19

{
  "Query": {
    "Condition": "Requires replacement of total knee",
    "CPT": "27443",
    "Procedure_name": "Arthroplasty, femoral condyles or tibial plateau(s), knee; with debridement and partial synovectomy"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Knee_Replacement_Arthroplasty",
  "Referred Sections": [
    "Total Knee Replacement",
    "Arthroscopic or Open Abrasion Arthroplasty Procedures of the Patella (without prosthesis), Femoral Condyles, or Tibial Plateau",
    "Codes (CMM-311)"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "Total knee replacement is medically necessary for a distal femur fracture when imaging demonstrates a fracture of the distal femur, including the trochlea or condyles, and conservative management or surgical fixation is not a reasonable option.",
      "Condition/Indication": "Fracture of distal femur",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Conservative management or surgical fixation must not be considered a reasonable option.",
      "Document required": "Imaging report demonstrating the distal femur fracture and clinical documentation explaining why conservative management or surgical fixation is not reasonable.",
      "Source text": "Total knee replacement is considered medically necessary for ANY of the following conditions when ALL of the associated criteria have been met: Fracture of Distal Femur; imaging shows a fracture of the distal femur (trochlea, condyles); conservative management or surgical fixation is not considered a reasonable option."
    },
    {
      "Criterion ID": "2",
      "Criterion": "For osteoarthritis or avascular necrosis, imaging or arthroscopic findings must demonstrate either severe knee osteoarthritis or avascular necrosis of the femoral condyles and/or proximal tibia.",
      "Condition/Indication": "Osteoarthritis or avascular necrosis",
      "Logic": "AND with Criteria 3 and 4; within the imaging finding, OR between severe osteoarthritis and avascular necrosis",
      "Threshold": "Severe osteoarthritis requires Kellgren-Lawrence Grade III or IV, Outerbridge Grade IV, or Modified Outerbridge Grade IV.",
      "Exception/Exclusion": "For Outerbridge Grade IV arthroscopic findings or Modified Outerbridge Grade IV MRI findings, the patient must not be a candidate for a joint-sparing procedure.",
      "Document required": "Imaging or arthroscopy report documenting one of the following: severe unicompartmental, bicompartmental, or tricompartmental osteoarthritis with the applicable grade; or avascular necrosis of the femoral condyles and/or proximal tibia. If applicable, documentation that the patient is not a candidate for a joint-sparing procedure.",
      "Source text": "Imaging or arthroscopic findings show EITHER severe unicompartmental, bicompartmental, or tricompartmental osteoarthritis as evidenced by Kellgren-Lawrence Grade III or IV, Outerbridge Classification Grade IV with no candidacy for joint-sparing procedure, or Modified Outerbridge Classification Grade IV with no candidacy for joint-sparing procedure; OR avascular necrosis of the femoral condyles and/or proximal tibia."
    },
    {
      "Criterion ID": "3",
      "Criterion": "Symptoms must include function-limiting knee pain at short distances and loss of knee function interfering with age-appropriate activities of daily living and/or employment.",
      "Condition/Indication": "Osteoarthritis or avascular necrosis",
      "Logic": "AND; both symptom components are required",
      "Threshold": "Function-limiting pain for at least 3 months; walking less than one-quarter mile or limiting activity to 2 city blocks may demonstrate the short-distance limitation.",
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation describing pain duration, walking/activity limitation, and loss of knee function affecting activities of daily living and/or employment.",
      "Source text": "Symptoms include BOTH function-limiting pain at short distances ... for at least three (3) months duration and loss of knee function which interferes with the ability to carry out age-appropriate activities of daily living and/or demands of employment."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The patient must have failed provider-directed nonsurgical management.",
      "Condition/Indication": "Osteoarthritis or avascular necrosis",
      "Logic": "AND with Criteria 2 and 3",
      "Threshold": "At least 3 months' duration",
      "Exception/Exclusion": "Provider-directed nonsurgical management may be inappropriate if the medical record clearly documents why it is not appropriate.",
      "Document required": "Records documenting the provider-directed nonsurgical treatments attempted, treatment duration, response or failure, or a clear medical-record explanation of why nonsurgical management is inappropriate.",
      "Source text": "Failure of provider-directed non-surgical management for at least three (3) months' duration. Criteria exception: Provider-directed non-surgical management may be inappropriate. The medical record must clearly document why provider-directed non-surgical management is not appropriate."
    },
    {
      "Criterion ID": "5",
      "Criterion": "Reasonably modifiable medical and behavioral health comorbidities should be preoperatively optimized.",
      "Condition/Indication": "Total knee replacement preoperative optimization",
      "Logic": null,
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Preoperative documentation of optimization of reasonably modifiable medical and behavioral health comorbidities.",
      "Source text": "It is incumbent on the surgeon to preoperatively optimize reasonably modifiable medical and behavioral health comorbidities."
    }
  ],
  "Non-Indications": [
    {
      "Non-Indication": "Arthroscopic or open abrasion arthroplasty procedures of the knee tibial plateau(s), patella, and/or femoral condyle(s), with or without debridement and partial synovectomy, are not medically necessary for symptomatic knee osteoarthritis.",
      "Condition/Indication": "Symptomatic knee osteoarthritis",
      "Source text": "Arthroscopic or open abrasion arthroplasty procedures of the knee tibial plateau(s), patella, and/or femoral condyle(s) (with or without debridement and partial synovectomy) are considered not medically necessary for the treatment of symptomatic knee osteoarthritis."
    },
    {
      "Non-Indication": "Total knee replacement for any other indication or condition not listed as medically necessary.",
      "Condition/Indication": "Any other indication or condition",
      "Source text": "Total knee replacement is considered not medically necessary for ANY other indication, condition."
    },
    {
      "Non-Indication": "Joint instability due to lack of collateral ligament integrity that is not amenable to surgical correction.",
      "Condition/Indication": "Joint instability",
      "Source text": "Joint instability ... that is not amendable to surgical correction."
    },
    {
      "Non-Indication": "Fixed varus deformity greater than 30 degrees that is not amenable to surgical correction.",
      "Condition/Indication": "Fixed varus deformity",
      "Threshold": ">30 degrees",
      "Source text": ">30° of fixed varus deformity that is not amendable to surgical correction."
    },
    {
      "Non-Indication": "Fixed valgus deformity greater than 30 degrees that is not amenable to surgical correction.",
      "Condition/Indication": "Fixed valgus deformity",
      "Threshold": ">30 degrees",
      "Source text": ">30° of fixed valgus deformity that is not amendable to surgical correction."
    },
    {
      "Non-Indication": "Individuals undergoing dialysis.",
      "Condition/Indication": "Dialysis",
      "Source text": "Individuals undergoing dialysis."
    },
    {
      "Non-Indication": "Active local or systemic infection.",
      "Condition/Indication": "Active infection",
      "Source text": "Active local or systemic infection."
    },
    {
      "Non-Indication": "Vascular insufficiency, significant muscular atrophy of the leg, or severe neuromuscular disease compromising implant stability or postoperative recovery.",
      "Condition/Indication": "Vascular, muscular, or neuromuscular impairment",
      "Threshold": "Ankle brachial index <0.5 for vascular insufficiency",
      "Source text": "Vascular insufficiency (defined as ankle brachial index of <0.5), significant muscular atrophy of the leg, or neuromuscular disease that is severe enough to compromise implant stability or post-operative recovery."
    },
    {
      "Non-Indication": "Bicompartmental knee arthroplasty, whether modular or monolithic/nonmodular.",
      "Condition/Indication": "Bicompartmental knee arthroplasty",
      "Source text": "Bicompartmental knee arthroplasty (modular or monolithic/nonmodular) is considered experimental, investigational, or unproven."
    },
    {
      "Non-Indication": "Bi-unicompartmental knee arthroplasty.",
      "Condition/Indication": "Bi-unicompartmental knee arthroplasty",
      "Source text": "Bi-unicompartmental knee arthroplasty is considered experimental, investigational, or unproven."
    }
  ],
  "Important criteria & exceptions": [
    {
      "Item": "CPT 27443 is listed in the policy code table as arthroplasty of the femoral condyles or tibial plateau(s) with debridement and partial synovectomy.",
      "Source text": "27443 Arthroplasty, femoral condyles or tibial plateau(s), knee; with debridement and partial synovectomy."
    },
    {
      "Item": "The policy states that arthroscopic or open abrasion arthroplasty of the femoral condyles or tibial plateau(s), with or without debridement and partial synovectomy, is not medically necessary for symptomatic knee osteoarthritis.",
      "Source text": "Arthroscopic or open abrasion arthroplasty procedures ... with or without debridement and partial synovectomy ... are considered not medically necessary for the treatment of symptomatic knee osteoarthritis."
    },
    {
      "Item": "The listed procedure code does not by itself guarantee payment.",
      "Source text": "Prior authorization of a code listed in this table is not a guarantee of payment."
    }
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent Segment disease

S4  
S12

{
  "Query": {
    "Condition": "Adjacent Segment Disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to spinal fusion.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation that the requested three-column osteotomy will be performed with lumbar fusion.",
      "Source text": "Lumbar three-column osteotomy ... is considered medically necessary (in addition to fusion) when ALL of the following criteria have been met."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The procedure must address a fixed sagittal plane deformity requiring greater than 30 degrees of correction.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "OR with Criterion 3",
      "Threshold": ">30° of correction",
      "Exception/Exclusion": null,
      "Document required": "Documentation of a fixed sagittal plane deformity and the degree of correction required.",
      "Source text": "Performed for EITHER ... fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The procedure must address a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "OR with Criterion 2",
      "Threshold": "Cobb angle >60°",
      "Exception/Exclusion": null,
      "Document required": "Documentation of the large fixed coronal deformity, Cobb angle greater than 60 degrees, and that it is amenable to asymmetric osteotomy.",
      "Source text": "Performed for EITHER ... large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The criteria in the applicable lumbar fusion procedure-specific section must be met.",
      "Condition/Indication": "Three-Column Osteotomy; Adjacent Segment Disease",
      "Logic": "AND; applicable section is OR based on whether decompression is performed",
      "Threshold": null,
      "Exception/Exclusion": "The applicable section is CMM-609.4 when lumbar fusion is performed with decompression, or CMM-609.5 when performed without decompression. The supplied policy context does not include the detailed criteria within those sections.",
      "Document required": "Documentation demonstrating compliance with the applicable procedure-specific lumbar fusion criteria, including whether decompression is performed.",
      "Source text": "Criteria have been met in the applicable procedure-specific section: CMM-609.4: Lumbar Fusion with Decompression; CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression; and related listed sections."
    },
    {
      "Criterion ID": "5",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested procedure.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "AND",
      "Threshold": "≥6 months prior",
      "Exception/Exclusion": null,
      "Document required": "Documentation identifying the prior adjacent-level lumbar fusion and its date of performance.",
      "Source text": "The prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "6",
      "Criterion": "The criteria in the applicable lumbar fusion procedure-specific section for adjacent segment disease must be met.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "AND; one applicable section must apply",
      "Threshold": null,
      "Exception/Exclusion": "Use CMM-609.4 for lumbar fusion with decompression or CMM-609.5 for lumbar fusion without decompression.",
      "Document required": "Documentation demonstrating that the requested adjacent-segment lumbar fusion meets the applicable CMM-609.4 or CMM-609.5 criteria.",
      "Source text": "Lumbar fusion (arthrodesis) for adjacent segment disease is considered medically necessary when ALL ... criteria have been met: ... Criteria have been met in the applicable procedure-specific section: CMM-609.4 ... or CMM-609.5."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": []
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S4
S12

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring more than 30 degrees of correction.",
      "Condition/Indication": "Fixed sagittal plane deformity",
      "Logic": "ALL criteria in this section must be met; this is one of two alternative indications (OR) for the osteotomy.",
      "Threshold": ">30 degrees of correction",
      "Exception/Exclusion": null,
      "Document required": "Documentation demonstrating a fixed sagittal plane deformity and the planned correction requirement exceeding 30 degrees, with the osteotomy performed in addition to fusion.",
      "Source text": "CMM-609.2: Osteotomy—Three-Column Osteotomy: considered medically necessary in addition to fusion when performed for a fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to fusion for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Large, fixed coronal deformity",
      "Logic": "OR with the fixed sagittal plane deformity indication; ALL applicable criteria must otherwise be met.",
      "Threshold": ">60 degrees",
      "Exception/Exclusion": null,
      "Document required": "Documentation demonstrating a large fixed coronal deformity greater than 60 degrees and that it is amenable to asymmetric osteotomy, with the osteotomy performed in addition to fusion.",
      "Source text": "CMM-609.2: Osteotomy—Three-Column Osteotomy: considered medically necessary in addition to fusion when performed for large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The applicable lumbar fusion procedure-specific medical necessity criteria must be met.",
      "Condition/Indication": "Lumbar fusion associated with three-column osteotomy",
      "Logic": "AND with the applicable three-column osteotomy indication. The applicable procedure-specific section is determined by whether decompression is performed and by the clinical scenario.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation establishing that the criteria in the applicable procedure-specific lumbar fusion section have been met, including CMM-609.4, CMM-609.5, CMM-609.6, CMM-609.7, or CMM-609.8, as applicable.",
      "Source text": "CMM-609.2: Osteotomy—Three-Column Osteotomy: requires that criteria have been met in the applicable procedure-specific section."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the proposed lumbar fusion/osteotomy.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND with the applicable lumbar fusion procedure-specific criteria.",
      "Threshold": "At least 6 months prior",
      "Exception/Exclusion": null,
      "Document required": "Documentation of the date and level of the prior adjacent-level lumbar fusion demonstrating that it was performed at least 6 months before the proposed procedure.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "5",
      "Criterion": "The criteria in the applicable procedure-specific section for lumbar fusion with decompression or without decompression must be met.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND with the prior-fusion timing criterion. Select the applicable pathway: CMM-609.4 OR CMM-609.5.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation demonstrating compliance with either CMM-609.4, Lumbar Fusion with Decompression, or CMM-609.5, Lumbar Fusion without Decompression, as applicable.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: criteria must be met in the applicable procedure-specific section, CMM-609.4 or CMM-609.5."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": []
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S4
S12

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to fusion.",
      "Condition/Indication": "Three-column osteotomy",
      "Logic": "Required",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation confirming that the three-column osteotomy will be performed with lumbar fusion.",
      "Source text": "Lumbar three-column osteotomy ... is considered medically necessary (in addition to fusion) when ALL of the following criteria have been met."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The procedure must be performed for a fixed sagittal plane deformity requiring more than 30 degrees of correction.",
      "Condition/Indication": "Fixed sagittal plane deformity; pedicle subtraction osteotomy (PSO)",
      "Logic": "OR with Criterion 3",
      "Threshold": ">30° of correction",
      "Exception/Exclusion": null,
      "Document required": "Documentation of a fixed sagittal plane deformity and the planned correction exceeding 30 degrees.",
      "Source text": "Performed for EITHER of the following: fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The procedure must be performed for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Large, fixed coronal deformity",
      "Logic": "OR with Criterion 2",
      "Threshold": ">60°",
      "Exception/Exclusion": null,
      "Document required": "Documentation of the fixed coronal deformity, Cobb angle or other documented measurement exceeding 60 degrees, and confirmation that it is amenable to asymmetric osteotomy.",
      "Source text": "Performed for EITHER of the following: large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "Required",
      "Threshold": "≥6 months since prior adjacent-level lumbar fusion",
      "Exception/Exclusion": null,
      "Document required": "Operative history or medical records documenting the date and level of the prior adjacent-level lumbar fusion.",
      "Source text": "The prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "5",
      "Criterion": "The criteria in the applicable procedure-specific lumbar fusion section must be met, either for lumbar fusion with decompression or lumbar fusion without decompression.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "Required; applicable pathway is OR: CMM-609.4 or CMM-609.5",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation demonstrating that the applicable criteria are met under CMM-609.4, Lumbar Fusion with Decompression, or CMM-609.5, Lumbar Fusion without Decompression.",
      "Source text": "Criteria have been met in the applicable procedure-specific section: CMM-609.4: Lumbar Fusion with Decompression; CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy indication requires either a fixed sagittal plane deformity requiring >30 degrees of correction or a large, fixed coronal deformity >60 degrees amenable to asymmetric osteotomy.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested procedure.",
    "The applicable lumbar fusion criteria under CMM-609.4 or CMM-609.5 must also be satisfied."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S12
S8
S10
S4

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.2: Osteotomy",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The three-column lumbar osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring more than 30 degrees of correction, or a large fixed coronal deformity greater than 60 degrees amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-column osteotomy; adjacent segment disease",
      "Logic": "ALL procedure requirements must be met; deformity indication is ANY of the listed alternatives.",
      "Threshold": "Fixed sagittal correction >30 degrees OR fixed coronal deformity >60 degrees",
      "Exception/Exclusion": "None stated.",
      "Document required": "Operative plan and imaging documenting the fixed sagittal or coronal deformity, the required degree of correction, and that fusion will be performed in conjunction with the osteotomy.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: medically necessary in addition to fusion for a fixed sagittal plane deformity requiring >30° correction or a large, fixed coronal deformity >60° amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least six months before the planned procedure.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "Required AND criterion.",
      "Threshold": "Prior fusion performed ≥6 months before planned surgery",
      "Exception/Exclusion": "None stated.",
      "Document required": "Prior operative report and medical records documenting the date and level(s) of the adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "3",
      "Criterion": "Criteria for the applicable lumbar fusion procedure must be met: lumbar fusion with decompression under CMM-609.4 or lumbar fusion without decompression under CMM-609.5.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "At least one applicable pathway must be met; all associated criteria within the selected pathway are required.",
      "Threshold": "None",
      "Exception/Exclusion": "The applicable pathway depends on whether decompression is performed.",
      "Document required": "Clinical records identifying whether decompression is planned and documenting all criteria under the applicable CMM-609.4 or CMM-609.5 pathway.",
      "Source text": "CMM-609.6: criteria must be met in the applicable procedure-specific section, CMM-609.4 or CMM-609.5."
    },
    {
      "Criterion ID": "4",
      "Criterion": "For lumbar fusion with decompression, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Condition/Indication": "Adjacent segment disease with decompression; actual instability, anticipated iatrogenic instability, adult symptomatic degenerative spinal deformity, or disc herniation",
      "Logic": "Required for the CMM-609.4 pathway; applies to the applicable CMM-609.4 indication.",
      "Threshold": "None",
      "Exception/Exclusion": "None stated.",
      "Document required": "Clinical evaluation and supporting records establishing candidacy for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Source text": "CMM-609.4: the individual is a candidate for lumbar decompression or lumbar corpectomy per CMM-608."
    },
    {
      "Criterion ID": "5",
      "Criterion": "For actual instability with decompression, imaging must demonstrate at least one qualifying finding: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis with qualifying progression, Grade III or higher with at least 50% anterior slippage or progression, progressive spinal pain without confirmatory imaging progression, or multilevel spondylolysis; postoperative instability from facet excision exceeding 50% bilaterally or at least 75% of one facet; pars fracture; or prior decompression causing iatrogenic spondylolisthesis.",
      "Condition/Indication": "Actual instability",
      "Logic": "At least one imaging or structural instability finding is required.",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher; Grade III or higher with ≥50% anterior slippage; facet excision >50% bilaterally or ≥75% of one facet",
      "Exception/Exclusion": "If instability is created or identified intraoperatively, the listed imaging criteria are not required.",
      "Document required": "Flexion-extension or supine/upright radiographs, other applicable imaging, prior operative reports, and documentation of the specific instability finding.",
      "Source text": "CMM-609.4: Actual Instability imaging findings and criteria exception for instability created and/or identified intra-operatively."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For anticipated iatrogenic instability with decompression, the planned procedure must be expected to create instability through facet excision exceeding 50% bilaterally or at least 75% of one facet, pars interarticularis removal requiring fusion, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or complete/partial corpectomy removing at least one-third of the vertebral body.",
      "Condition/Indication": "Anticipated iatrogenic instability",
      "Logic": "At least one listed cause of anticipated instability is required.",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of one facet; corpectomy removes ≥1/3 of vertebral body; Meyerding Grade I or higher",
      "Exception/Exclusion": "Corpectomy criterion does not apply to resection of osteophytes alone.",
      "Document required": "Operative plan describing the expected facet, pars, decompression, or vertebral body removal and the need for fusion to maintain stability.",
      "Source text": "CMM-609.4: Anticipated Iatrogenic Instability."
    },
    {
      "Criterion ID": "7",
      "Criterion": "For adult symptomatic degenerative spinal deformity with decompression, imaging must demonstrate coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "At least one coronal or sagittal deformity criterion is required.",
      "Threshold": "Cobb angle >30°; sagittal vertical axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": "Coronal deformity may also be demonstrated by asymmetric disc collapse causing symptomatic foraminal narrowing or global coronal imbalance causing head and trunk shift off midline.",
      "Document required": "Standing radiographs or other imaging documenting Cobb angle, sagittal vertical axis, pelvic incidence-lumbar lordosis mismatch, asymmetric disc collapse, or global coronal imbalance.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For initial disc herniation with decompression, the individual must be a candidate for initial primary lumbar discectomy and advanced imaging must show a qualifying herniation: extraforaminal L5-S1 herniation where a far-lateral approach is not feasible due to iliac wings, foraminal herniation requiring facet resection that would cause iatrogenic instability, or lumbar herniation at the spinal cord level due to a low-lying conus medullaris.",
      "Condition/Indication": "Initial disc herniation",
      "Logic": "Candidate status AND at least one qualifying imaging finding.",
      "Threshold": "None",
      "Exception/Exclusion": "None stated.",
      "Document required": "Documentation supporting candidacy for initial primary lumbar discectomy and advanced imaging identifying the qualifying herniation and anatomic reason fusion is required.",
      "Source text": "CMM-609.4: Initial Disc Herniation."
    },
    {
      "Criterion ID": "9",
      "Criterion": "For recurrent disc herniation with decompression, the individual must be a candidate for repeat lumbar discectomy and imaging must show anterolisthesis at the requested level causing dynamic instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Recurrent disc herniation",
      "Logic": "Candidate status AND at least one qualifying imaging finding.",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher",
      "Exception/Exclusion": "None stated.",
      "Document required": "Documentation supporting candidacy for repeat lumbar discectomy and imaging showing anterolisthesis with the required instability or grade.",
      "Source text": "CMM-609.4: Recurrent Disc Herniation."
    },
    {
      "Criterion ID": "10",
      "Criterion": "For second or greater recurrent disc herniation with decompression, the individual must be a candidate for repeat lumbar discectomy.",
      "Condition/Indication": "Second or greater recurrent disc herniation",
      "Logic": "Required criterion.",
      "Threshold": "Second or greater recurrence",
      "Exception/Exclusion": "None stated.",
      "Document required": "Records documenting the number of recurrences and candidacy for repeat lumbar discectomy under CMM-606.3.",
      "Source text": "CMM-609.4: Second or Greater Recurrent Disc Herniation."
    },
    {
      "Criterion ID": "11",
      "Criterion": "For lumbar fusion without decompression for degenerative spondylolisthesis without spondylolysis, imaging must demonstrate dynamic instability or Meyerding Grade II or higher spondylolisthesis; the patient must have significant daily pain with clinically significant functional impairment; conservative treatment must provide less than clinically meaningful improvement; and there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis",
      "Logic": "ALL listed criteria are required; imaging criterion is OR.",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher; conservative management ≥3 consecutive months",
      "Exception/Exclusion": "Medication or exercise treatment may be omitted if contraindicated.",
      "Document required": "Imaging reports, functional pain history, treatment records for prescription medications and/or provider-directed exercise, and behavioral health assessment.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For lumbar fusion without decompression for spondylolisthesis with spondylolysis, imaging must show a qualifying finding; the patient must have significant daily pain with clinically significant functional impairment; conservative treatment must provide less than clinically meaningful improvement; and there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis",
      "Logic": "ALL listed criteria are required; imaging criterion is ANY of the listed findings.",
      "Threshold": "Meyerding Grade III or higher with ≥50% anterior slippage; conservative management ≥3 consecutive months",
      "Exception/Exclusion": "Medication or exercise treatment may be omitted if contraindicated.",
      "Document required": "Plain radiographs documenting the qualifying spondylolisthesis/spondylolysis finding, functional pain history, conservative treatment records, and behavioral health assessment.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": "13",
      "Criterion": "For lumbar fusion without decompression for discogenic lower back pain or degenerative disc disease, imaging must show moderate to severe single-level disc degeneration; chronic unremitting discogenic axial pain and disability must be present for at least one year; pain must cause significant daily functional impairment; structured physician-supervised multimodal nonoperative care must include regular appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two specified treatments; and there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "ALL listed criteria are required; at least TWO nonoperative treatments are required.",
      "Threshold": "Symptoms ≥1 year; medication and/or provider-directed exercise ≥12 consecutive months",
      "Exception/Exclusion": "Medication or exercise treatment may be omitted if contraindicated.",
      "Document required": "Plain radiographs and CT/MRI, documentation of symptom duration and functional impairment, physician-supervised treatment records with appointments and follow-up, records for at least two failed treatments, and behavioral health assessment.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": "14",
      "Criterion": "For lumbar fusion without decompression for adult symptomatic degenerative spinal deformity, imaging must demonstrate a qualifying coronal or sagittal deformity; conservative treatment must provide less than clinically meaningful improvement for at least three consecutive months; and there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "ALL listed criteria are required; imaging criterion is OR, and conservative-treatment option is OR.",
      "Threshold": "Cobb angle >30°; sagittal vertical axis >8 cm; pelvic incidence-lumbar lordosis >15°; conservative management ≥3 consecutive months",
      "Exception/Exclusion": "Medication or provider-directed exercise may be omitted if contraindicated.",
      "Document required": "Imaging measurements, functional symptom documentation, records of medication and/or provider-directed exercise treatment, and behavioral health assessment.",
      "Source text": "CMM-609.5: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "15",
      "Criterion": "Nicotine-free status must be documented for the applicable fusion indication.",
      "Condition/Indication": "All applicable lumbar fusion pathways under CMM-609.4 and CMM-609.5",
      "Logic": "Either the individual is a never-smoker OR has abstained from smoking, smokeless tobacco, and nicotine replacement therapy for at least six weeks before surgery with objective cotinine testing within the laboratory's normal range.",
      "Threshold": "Nicotine abstinence ≥6 weeks before planned surgery",
      "Exception/Exclusion": "None stated.",
      "Document required": "Documentation of never-smoking status or serum, urinary, or saliva cotinine test results verified as within the normal range for the testing method and laboratory.",
      "Source text": "CMM-609.4 and CMM-609.5: Documentation of nicotine-free status."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy is considered medically necessary only in addition to fusion and requires either a fixed sagittal deformity requiring >30° correction or a large fixed coronal deformity >60° amenable to asymmetric osteotomy.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have been performed at least 6 months before the planned surgery.",
    "The applicable CMM-609.4 or CMM-609.5 lumbar fusion criteria must also be satisfied.",
    "When instability is created or identified intraoperatively, the actual-instability imaging criteria in CMM-609.4 are not required.",
    "For anticipated iatrogenic instability, a corpectomy must remove at least one-third of the vertebral body; osteophyte resection alone does not qualify.",
    "Nicotine-free status is required through either documented never-smoking status or at least 6 weeks of abstinence validated by objective cotinine testing."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S12
S4
S10

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.2: Osteotomy",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested procedure.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND",
      "Threshold": "Prior fusion ≥6 months before surgery",
      "Exception/Exclusion": null,
      "Document required": "Documentation of the date and level(s) of the prior adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Lumbar fusion for adjacent segment disease is medically necessary when the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The three-column osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring more than 30 degrees of correction.",
      "Condition/Indication": "Fixed sagittal plane deformity",
      "Logic": "OR with Criterion 3; AND with applicable lumbar fusion criteria",
      "Threshold": "Correction required >30°",
      "Exception/Exclusion": null,
      "Document required": "Imaging and clinical documentation demonstrating a fixed sagittal plane deformity and the degree of correction required.",
      "Source text": "CMM-609.2: Three-column osteotomy is medically necessary when performed for a fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The three-column osteotomy must be performed in addition to fusion for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Large, fixed coronal deformity",
      "Logic": "OR with Criterion 2; AND with applicable lumbar fusion criteria",
      "Threshold": "Coronal deformity >60°",
      "Exception/Exclusion": "The deformity must be amenable to asymmetric osteotomy.",
      "Document required": "Imaging and clinical documentation demonstrating a large fixed coronal deformity, its Cobb angle, and suitability for asymmetric osteotomy.",
      "Source text": "CMM-609.2: Three-column osteotomy is medically necessary for large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The applicable lumbar fusion without decompression criteria must be met under one of the following condition categories: degenerative spondylolisthesis without spondylolysis, spondylolisthesis with spondylolysis, discogenic lower back pain/degenerative disc disease, or adult symptomatic degenerative spinal deformity.",
      "Condition/Indication": "Lumbar fusion without decompression associated with adjacent segment disease",
      "Logic": "AND with the osteotomy indication and adjacent-segment timing; OR among the four condition categories",
      "Threshold": null,
      "Exception/Exclusion": "Only the criteria associated with the applicable condition category are required.",
      "Document required": "Documentation identifying the applicable condition category and demonstrating all associated criteria described in Criteria 5 through 12.",
      "Source text": "CMM-609.5: Lumbar fusion without decompression is medically necessary when performed for any listed condition when all associated criteria have been met."
    },
    {
      "Criterion ID": "5",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, imaging must show either dynamic segmental instability or Meyerding Grade II or higher spondylolisthesis at the requested level(s).",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis",
      "Logic": "OR between imaging findings; AND with all other criteria in this condition category",
      "Threshold": "Difference in translational alignment >3 mm between views; or Meyerding Grade ≥II",
      "Exception/Exclusion": null,
      "Document required": "Flexion-extension plain radiographs or comparison of supine and upright imaging showing >3 mm translational difference, or imaging documenting Meyerding Grade II or higher spondylolisthesis.",
      "Source text": "CMM-609.5: Imaging must show dynamic instability with a difference in translational alignment >3 mm between views or Meyerding Grade II or higher spondylolisthesis."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For spondylolisthesis with spondylolysis, imaging must demonstrate at least one specified finding: Meyerding Grade I or II anterolisthesis with radiographic progression; Meyerding Grade III or higher with at least 50% anterior slippage or radiographic progression; progressive spinal pain without confirmatory imaging progression; or multilevel spondylolysis on plain radiographs.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis, including isthmic spondylolisthesis",
      "Logic": "OR among imaging findings; AND with all other criteria in this condition category",
      "Threshold": "Meyerding Grade III or higher; ≥50% anterior slippage when applicable",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and other relevant imaging documenting the applicable spondylolisthesis, progression, anterior slippage, progressive spinal pain, or multilevel spondylolysis.",
      "Source text": "CMM-609.5: Imaging findings for spondylolisthesis with spondylolysis include any of the listed findings."
    },
    {
      "Criterion ID": "7",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, plain radiographs and advanced imaging must show moderate to severe single-level disc degeneration at the requested level(s).",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND with all other criteria in this condition category",
      "Threshold": null,
      "Exception/Exclusion": "Single-level disease is required.",
      "Document required": "Plain x-rays and CT or MRI demonstrating moderate to severe single-level disc degeneration at the requested level(s).",
      "Source text": "CMM-609.5: Plain x-rays and advanced imaging must show moderate to severe single-level disc degeneration."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show either coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "OR between coronal and sagittal deformity; AND with all other criteria in this condition category",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; or PI-LL >15°",
      "Exception/Exclusion": null,
      "Document required": "Imaging documenting one or more qualifying coronal findings—Cobb angle >30°, asymmetric disc collapse with symptomatic foraminal narrowing, or global coronal imbalance—or qualifying sagittal findings—sagittal vertebral axis >8 cm or pelvic incidence-lumbar lordosis mismatch >15°.",
      "Source text": "CMM-609.5: Imaging must show qualifying coronal plane deformity or sagittal imbalance."
    },
    {
      "Criterion ID": "9",
      "Criterion": "The patient must have significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Degenerative spondylolisthesis, spondylolisthesis with spondylolysis, or discogenic lower back pain/DDD",
      "Logic": "AND with the applicable condition-specific criteria",
      "Threshold": null,
      "Exception/Exclusion": "Examples include inability to perform household chores or prolonged standing.",
      "Document required": "Clinical documentation describing daily pain severity and resulting functional impairment.",
      "Source text": "CMM-609.5: Symptoms must include significant daily pain defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "10",
      "Criterion": "There must be less than clinically meaningful improvement after conservative treatment with either prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or a provider-directed exercise program.",
      "Condition/Indication": "Degenerative spondylolisthesis, spondylolisthesis with spondylolysis, or adult symptomatic degenerative spinal deformity",
      "Logic": "OR between treatment options; AND with the applicable condition-specific criteria",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Treatment records identifying the therapy, duration, adherence, and inadequate clinical response; or documentation of contraindication.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either listed medication treatment or provider-directed exercise for at least 3 consecutive months, unless contraindicated."
    },
    {
      "Criterion ID": "11",
      "Criterion": "For discogenic lower back pain/DDD, chronic unremitting discogenic axial low back pain and associated disability must be present, with structured physician-supervised multimodal nonoperative care including regular appointments and follow-up evaluation.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND",
      "Threshold": "Symptoms present for at least 1 year",
      "Exception/Exclusion": null,
      "Document required": "Clinical records documenting chronic unremitting discogenic axial pain, associated disability, regularly scheduled supervised care, and follow-up evaluations.",
      "Source text": "CMM-609.5: Chronic unremitting discogenic axial lower back pain and disability secondary to single-level DDD must be present for at least one year, with structured physician-supervised multimodal care."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For discogenic lower back pain/DDD, there must be less than clinically meaningful improvement with at least two specified nonoperative treatments.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "At least 2 treatment modalities required; AND with all other criteria in this condition category",
      "Threshold": "Medication and provider-directed exercise options require at least 12 consecutive months",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Documentation of at least two treatments, including duration, adherence, and response. Options include prescription-strength medications, provider-directed exercise, same-level epidural steroid injections or selective nerve root blocks, and facet injections, medial branch blocks, or radiofrequency ablation.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with at least two listed treatments is required; medications and exercise are specified for at least 12 consecutive months."
    },
    {
      "Criterion ID": "13",
      "Criterion": "There must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "All applicable lumbar fusion condition categories",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Examples include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Behavioral health assessment or clinical documentation confirming absence of unmanaged significant mental or behavioral health disorders.",
      "Source text": "CMM-609.5: Absence of unmanaged significant mental and/or behavioral health disorders is required."
    },
    {
      "Criterion ID": "14",
      "Criterion": "Nicotine-free status must be documented.",
      "Condition/Indication": "All applicable lumbar fusion condition categories",
      "Logic": "OR between nicotine-free documentation options; AND with other applicable criteria",
      "Threshold": "Nicotine abstinence for at least 6 weeks before planned surgery when testing is used",
      "Exception/Exclusion": "A never-smoker satisfies the requirement. Alternatively, the patient must abstain from smoking, smokeless tobacco, and/or nicotine replacement therapy and have objective cotinine testing within the normal range for the testing method and laboratory.",
      "Document required": "Documentation of never-smoker status, or serum, urine, or saliva cotinine testing verified within the laboratory's normal range, with documentation of at least 6 weeks of abstinence.",
      "Source text": "CMM-609.5: Documentation of nicotine-free status requires either never-smoker status or at least 6 weeks of abstinence validated by objective cotinine testing."
    },
    {
      "Criterion ID": "15",
      "Criterion": "The applicable procedure-specific lumbar fusion criteria must be met in addition to the three-column osteotomy criteria.",
      "Condition/Indication": "Three-column osteotomy performed with fusion for adjacent segment disease",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "The applicable section may include CMM-609.3, CMM-609.4, CMM-609.5, CMM-609.6, CMM-609.7, or CMM-609.8; for this request, CMM-609.6 and CMM-609.5 apply.",
      "Document required": "Complete documentation supporting the adjacent segment disease criteria, the applicable lumbar fusion pathway, and the requested three-column osteotomy.",
      "Source text": "CMM-609.2: Three-column osteotomy is medically necessary only when criteria have been met in the applicable procedure-specific section, including CMM-609.5 and CMM-609.6."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "Three-column osteotomy must be performed in addition to fusion.",
    "The three-column osteotomy indication requires either a fixed sagittal plane deformity requiring >30° correction or a large fixed coronal deformity >60° amenable to asymmetric osteotomy.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested procedure.",
    "All associated criteria in the applicable lumbar fusion condition category must be met.",
    "Conservative treatment requirements may be waived when the treatment is contraindicated.",
    "Nicotine-free status may be established by never-smoker status or by at least 6 weeks of abstinence with normal objective cotinine testing."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S12  
S4  
S8  
S10

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.2: Osteotomy",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The three-column lumbar osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring greater than 30 degrees of correction.",
      "Condition/Indication": "Three-column osteotomy; fixed sagittal plane deformity",
      "Logic": "OR with Criterion 2",
      "Threshold": ">30 degrees of correction",
      "Exception/Exclusion": null,
      "Document required": "Documentation of a fixed sagittal plane deformity and the planned correction angle.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: performed for a fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The three-column lumbar osteotomy must be performed in addition to fusion for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-column osteotomy; large fixed coronal deformity",
      "Logic": "OR with Criterion 1",
      "Threshold": ">60 degrees",
      "Exception/Exclusion": null,
      "Document required": "Documentation of a large fixed coronal deformity, Cobb angle greater than 60 degrees, and that the deformity is amenable to asymmetric osteotomy.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND with all other applicable criteria",
      "Threshold": "At least 6 months prior",
      "Exception/Exclusion": null,
      "Document required": "Operative history documenting the date and level of the prior adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "4",
      "Criterion": "Criteria must be met in the applicable lumbar fusion procedure-specific section: lumbar fusion with decompression or lumbar fusion without decompression.",
      "Condition/Indication": "Adjacent segment disease; associated lumbar fusion",
      "Logic": "AND; use either the with-decompression branch or the without-decompression branch as applicable",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation identifying whether decompression is planned and demonstrating compliance with all applicable criteria in CMM-609.4 or CMM-609.5.",
      "Source text": "CMM-609.6: criteria must be met in the applicable procedure-specific section, including CMM-609.4 or CMM-609.5."
    },
    {
      "Criterion ID": "5",
      "Criterion": "For lumbar fusion with decompression, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Condition/Indication": "Lumbar fusion with decompression",
      "Logic": "AND with the applicable imaging/clinical indication and nicotine-free-status criteria",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation supporting candidacy for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Source text": "CMM-609.4: the individual is a candidate for lumbar decompression or lumbar corpectomy per CMM-608."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For lumbar fusion with decompression due to actual instability, imaging must demonstrate an eligible instability condition: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis meeting one of the listed progression, severity, pain, or multilevel spondylolysis findings; postoperative instability from facet excision exceeding 50% bilaterally or 75% of a single facet; pars fracture; or iatrogenic spondylolisthesis after prior decompression.",
      "Condition/Indication": "Actual instability",
      "Logic": "OR among the listed imaging findings; AND with decompression candidacy and nicotine-free status",
      "Threshold": ">3 mm translational difference; Meyerding Grade II or higher; Grade III or higher with ≥50% anterior slippage; facet excision >50% bilaterally or ≥75% of one facet",
      "Exception/Exclusion": "If instability is created or identified intraoperatively, the listed preoperative imaging criteria are not required.",
      "Document required": "Flexion-extension or supine/upright imaging, spondylolisthesis grade and slippage measurements, plain radiographs showing progression where applicable, documentation of pars fracture or prior decompression, and operative details for facet-related instability.",
      "Source text": "CMM-609.4: Actual Instability imaging findings."
    },
    {
      "Criterion ID": "7",
      "Criterion": "For lumbar fusion with decompression due to anticipated iatrogenic instability, the planned decompression must be expected to create instability through facet excision, pars interarticularis removal, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or complete/partial corpectomy removing at least one-third of the vertebral body.",
      "Condition/Indication": "Anticipated iatrogenic instability",
      "Logic": "OR among the listed causes; AND with decompression candidacy and nicotine-free status",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of one facet; corpectomy removal of at least one-third of the vertebral body; Meyerding Grade I or higher",
      "Exception/Exclusion": "Corpectomy for resection of osteophytes alone does not qualify.",
      "Document required": "Operative plan describing the anticipated facet or pars removal, spondylolisthesis with foraminal stenosis, or extent of planned corpectomy.",
      "Source text": "CMM-609.4: Anticipated Iatrogenic Instability."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For lumbar fusion with decompression due to adult symptomatic degenerative spinal deformity, imaging must show either a qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "OR between coronal and sagittal deformity; AND with decompression candidacy and nicotine-free status",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": null,
      "Document required": "Standing spinal imaging documenting Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis, or pelvic incidence-lumbar lordosis.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "9",
      "Criterion": "For lumbar fusion without decompression due to degenerative spondylolisthesis without spondylolysis, imaging must show dynamic instability or Meyerding Grade II or higher spondylolisthesis, with significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis",
      "Logic": "Imaging finding AND significant functional pain AND failed conservative treatment AND absence of unmanaged significant mental/behavioral health disorders AND nicotine-free status",
      "Threshold": ">3 mm translational difference between views; Meyerding Grade II or higher",
      "Exception/Exclusion": null,
      "Document required": "Dynamic or comparative imaging, spondylolisthesis grade, and clinical documentation of daily pain with functional impairment such as inability to perform household chores or prolonged standing.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": "10",
      "Criterion": "For lumbar fusion without decompression due to spondylolisthesis with spondylolysis, imaging must show Meyerding Grade I or II with progression, Grade III or higher with at least 50% anterior slippage or progression, progressive spinal pain without confirmatory progression imaging, or multilevel spondylolysis.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis",
      "Logic": "OR among the listed imaging/clinical findings; AND with significant functional pain, failed conservative treatment, absence of unmanaged significant mental/behavioral health disorders, and nicotine-free status",
      "Threshold": "Grade III or higher; ≥50% anterior slippage",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and other relevant imaging documenting spondylolisthesis grade, anterior slippage, progression, progressive spinal pain, or multilevel spondylolysis.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": "11",
      "Criterion": "For lumbar fusion without decompression for degenerative or isthmic spondylolisthesis, symptoms must include significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Degenerative spondylolisthesis or spondylolisthesis with spondylolysis",
      "Logic": "AND with the applicable imaging criteria and other branch criteria",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical records describing daily pain and functional impairment, such as inability to perform household chores or prolonged standing.",
      "Source text": "CMM-609.5: symptoms include significant level of pain on a daily basis defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For lumbar fusion without decompression for degenerative or isthmic spondylolisthesis, there must be less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or a provider-directed exercise program, unless contraindicated, for at least 3 consecutive months.",
      "Condition/Indication": "Degenerative spondylolisthesis or spondylolisthesis with spondylolysis",
      "Logic": "Less than meaningful improvement with either treatment option; AND with the other applicable criteria",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment may be omitted when contraindicated.",
      "Document required": "Treatment history, medication records, therapy prescriptions, attendance/progress notes, treatment duration, contraindications if applicable, and response demonstrating less than clinically meaningful improvement.",
      "Source text": "CMM-609.5: less than clinically meaningful improvement with either listed treatment for at least three consecutive months."
    },
    {
      "Criterion ID": "13",
      "Criterion": "For lumbar fusion without decompression, there must be an absence of unmanaged significant mental and/or behavioral health disorders.",
      "Condition/Indication": "Degenerative or isthmic spondylolisthesis; other applicable fusion indications",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Examples of disorders include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment or clinical documentation showing that significant disorders are absent or managed.",
      "Source text": "CMM-609.5: absence of unmanaged significant mental and/or behavioral health disorders."
    },
    {
      "Criterion ID": "14",
      "Criterion": "Nicotine-free status must be documented for the applicable fusion indication.",
      "Condition/Indication": "Lumbar fusion with or without decompression",
      "Logic": "Either a never-smoker OR abstinence with objective testing",
      "Threshold": "No smoking, smokeless tobacco, or nicotine replacement therapy for at least 6 weeks before planned surgery; cotinine within the normal laboratory range",
      "Exception/Exclusion": "A documented never-smoker satisfies the requirement without the stated abstinence-testing pathway.",
      "Document required": "Smoking and nicotine-use history; either documentation of never-smoking or objective serum, urinary, or saliva cotinine testing verified within the normal range for the testing method and laboratory.",
      "Source text": "CMM-609.4 and CMM-609.5: documentation of nicotine-free status."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy must be performed in addition to fusion.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have occurred at least 6 months before the requested procedure.",
    "The applicable lumbar fusion criteria must also be satisfied under CMM-609.4 or CMM-609.5.",
    "If instability is created or identified intraoperatively, the actual-instability imaging criteria are not required.",
    "For anticipated corpectomy-related instability, removal of osteophytes alone does not qualify as removal of at least one-third of the vertebral body.",
    "Nicotine-free status may be established by documentation that the individual is a never-smoker or by at least 6 weeks of abstinence validated by objective cotinine testing."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease 

S12
S8
S10
S4

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression",
    "CMM-609.2: Osteotomy"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring greater than 30 degrees of correction.",
      "Condition/Indication": "Three-column osteotomy; fixed sagittal plane deformity",
      "Logic": "AND with all other three-column osteotomy criteria; OR with large fixed coronal deformity criterion",
      "Threshold": "Correction >30 degrees",
      "Exception/Exclusion": null,
      "Document required": "Documentation of a fixed sagittal plane deformity and the degree of correction required, with operative and treatment plan documentation confirming that the osteotomy will be performed in addition to fusion.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: performed for a fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to fusion for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-column osteotomy; large fixed coronal deformity",
      "Logic": "AND with all other three-column osteotomy criteria; OR with fixed sagittal plane deformity criterion",
      "Threshold": "Coronal deformity >60 degrees",
      "Exception/Exclusion": null,
      "Document required": "Imaging documenting the fixed coronal deformity, measurement of the Cobb angle, documentation that the deformity is amenable to asymmetric osteotomy, and documentation that the procedure will be performed in addition to fusion.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: performed for large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least six months before the planned procedure.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND with the applicable lumbar fusion criteria and three-column osteotomy criteria",
      "Threshold": "Prior fusion performed ≥6 months before planned surgery",
      "Exception/Exclusion": null,
      "Document required": "Prior operative report and medical records documenting the date and level(s) of the adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "4",
      "Criterion": "Criteria in the applicable procedure-specific lumbar fusion section must be met.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND with the prior-fusion timing and three-column osteotomy criteria; applicable pathway is OR: lumbar fusion with decompression OR lumbar fusion without decompression",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation supporting all criteria in either CMM-609.4 or CMM-609.5, according to whether decompression is planned.",
      "Source text": "CMM-609.6: Lumbar fusion for adjacent segment disease is medically necessary when the prior fusion timing criterion and criteria in the applicable procedure-specific section have been met."
    },
    {
      "Criterion ID": "5",
      "Criterion": "For the decompression pathway, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Condition/Indication": "Adjacent segment disease; lumbar fusion with decompression",
      "Logic": "AND with one qualifying CMM-609.4 indication, nicotine-free status, and other associated criteria",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical evaluation and treatment documentation establishing candidacy for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Source text": "CMM-609.4: Actual Instability, Anticipated Iatrogenic Instability, Adult Symptomatic Degenerative Spinal Deformity, and Initial Disc Herniation require candidacy for lumbar decompression or lumbar corpectomy per CMM-608."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For actual instability, imaging must demonstrate at least one qualifying instability condition: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis meeting one of the listed progression, slippage, pain, or multilevel spondylolysis findings; postoperative instability from facet excision exceeding 50% bilaterally or at least 75% of one facet; pars fracture; or prior decompression resulting in iatrogenic spondylolisthesis.",
      "Condition/Indication": "Actual instability; lumbar fusion with decompression",
      "Logic": "OR among the listed imaging/clinical instability findings; AND with CMM-608 candidacy and nicotine-free status",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher for degenerative spondylolisthesis; Meyerding Grade I or II with progression for spondylolisthesis with spondylolysis; Meyerding Grade III or higher with ≥50% anterior slippage or progression; facet excision >50% bilaterally or ≥75% of a single facet",
      "Exception/Exclusion": "When instability is created or identified intraoperatively, the listed imaging criteria are not required.",
      "Document required": "Flexion-extension or supine/upright radiographs, advanced imaging when applicable, documentation of Meyerding grade, slippage or progression, facet resection extent, pars fracture, or iatrogenic spondylolisthesis. If instability is intraoperative, provide operative documentation.",
      "Source text": "CMM-609.4: Actual Instability imaging findings and criteria exception for instability created and/or identified intra-operatively."
    },
    {
      "Criterion ID": "7",
      "Criterion": "For anticipated iatrogenic instability, the planned decompression must be expected to create instability through facet excision exceeding 50% bilaterally or at least 75% of one facet, pars interarticularis removal requiring fusion, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or complete/partial corpectomy removing at least one-third of the vertebral body.",
      "Condition/Indication": "Anticipated iatrogenic instability; lumbar fusion with decompression",
      "Logic": "OR among the listed causes; AND with CMM-608 candidacy and nicotine-free status",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of one facet; corpectomy removes ≥1/3 of vertebral body; spondylolisthesis Meyerding Grade ≥I",
      "Exception/Exclusion": "Corpectomy criterion does not apply to resection of osteophytes alone.",
      "Document required": "Operative plan and imaging documenting the anticipated facet excision, pars removal, spondylolisthesis with foraminal stenosis, or extent of planned corpectomy.",
      "Source text": "CMM-609.4: Anticipated Iatrogenic Instability."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show either qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity; lumbar fusion with decompression",
      "Logic": "OR between coronal plane deformity and sagittal imbalance; AND with CMM-608 candidacy and nicotine-free status",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": null,
      "Document required": "Standing spinal imaging documenting Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis, or pelvic incidence-lumbar lordosis measurement.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "9",
      "Criterion": "For the decompression pathway, documentation of nicotine-free status must show either that the individual is a never-smoker or that the individual has abstained from smoking, smokeless tobacco, and/or nicotine replacement therapy for at least six weeks before surgery with normal objective cotinine testing.",
      "Condition/Indication": "All applicable CMM-609.4 indications",
      "Logic": "OR between never-smoker status and qualifying abstinence with testing; AND with the applicable indication criteria",
      "Threshold": "Nicotine abstinence ≥6 weeks before planned surgery; cotinine within the normal range for the testing method and laboratory",
      "Exception/Exclusion": null,
      "Document required": "Smoking and nicotine-use history, plus serum, urine, or saliva cotinine test results when abstinence rather than never-smoker status is used.",
      "Source text": "CMM-609.4: Documentation of nicotine-free status."
    },
    {
      "Criterion ID": "10",
      "Criterion": "For the non-decompression pathway, degenerative spondylolisthesis without spondylolysis must show either dynamic segmental instability or Meyerding Grade II or higher spondylolisthesis at the requested level.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis; lumbar fusion without decompression",
      "Logic": "OR between dynamic instability and Meyerding Grade II or higher; AND with all other criteria under this indication",
      "Threshold": "Translational difference >3 mm between views; Meyerding Grade ≥II",
      "Exception/Exclusion": null,
      "Document required": "Flexion-extension radiographs or comparison of supine and upright images, and documentation of the Meyerding grade.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": "11",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, the individual must have significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation of daily pain and functional impairment, such as inability to perform household chores or prolonged standing.",
      "Source text": "CMM-609.5: Symptoms include significant level of pain on a daily basis defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, there must be less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or a provider-directed exercise program, unless contraindicated.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis; lumbar fusion without decompression",
      "Logic": "OR between medication management and provider-directed exercise program; AND with all other criteria under this indication",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Treatment records identifying therapies attempted, duration, adherence, response, and any contraindication.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either listed treatment for at least three consecutive months."
    },
    {
      "Criterion ID": "13",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": "Examples of excluded unmanaged disorders include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment and documentation that significant disorders are absent or managed.",
      "Source text": "CMM-609.5: Absence of unmanaged significant mental and/or behavioral health disorders."
    },
    {
      "Criterion ID": "14",
      "Criterion": "For spondylolisthesis with spondylolysis, imaging must show at least one qualifying finding: Meyerding Grade I or II with progression; Meyerding Grade III or higher with at least 50% anterior slippage or progression; progressive spinal pain without confirmatory imaging progression; or multilevel spondylolysis.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis; lumbar fusion without decompression",
      "Logic": "OR among the listed imaging or clinical findings; AND with all other criteria under this indication",
      "Threshold": "Meyerding Grade I-II with progression; Grade ≥III with ≥50% anterior slippage",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and clinical records documenting Meyerding grade, anterior slippage, progression, progressive spinal pain, or multilevel spondylolysis.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": "15",
      "Criterion": "For spondylolisthesis with spondylolysis, the individual must have significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation of daily pain and functional impairment.",
      "Source text": "CMM-609.5: Symptoms include significant level of pain on a daily basis defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "16",
      "Criterion": "For spondylolisthesis with spondylolysis, there must be less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or a provider-directed exercise program, unless contraindicated.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis; lumbar fusion without decompression",
      "Logic": "OR between medication management and provider-directed exercise program; AND with all other criteria under this indication",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Treatment records documenting therapies, duration, adherence, response, and contraindications.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either listed treatment for at least three consecutive months."
    },
    {
      "Criterion ID": "17",
      "Criterion": "For spondylolisthesis with spondylolysis, there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": "Examples include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment and documentation that significant disorders are absent or managed.",
      "Source text": "CMM-609.5: Absence of unmanaged significant mental and/or behavioral health disorders."
    },
    {
      "Criterion ID": "18",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, imaging must show moderate to severe single-level disc degeneration at the requested level.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": "Single level; moderate to severe degeneration",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and advanced imaging, such as CT or MRI, documenting moderate to severe single-level disc degeneration.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": "19",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, there must be chronic, unremitting discogenic axial low back pain and associated disability secondary to single-level lumbar DDD.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": "At least 1 year",
      "Exception/Exclusion": null,
      "Document required": "Clinical records documenting the diagnosis, chronicity, axial nature of pain, associated disability, and the affected single level.",
      "Source text": "CMM-609.5: Presence of chronic, unremitting, discogenic axial lower back pain and associated disability for at least one year."
    },
    {
      "Criterion ID": "20",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, symptoms must include significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation of daily pain and functional limitations.",
      "Source text": "CMM-609.5: Symptoms include significant level of pain on a daily basis defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "21",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, structured physician-supervised multimodal nonoperative care must include regularly scheduled appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two qualifying treatments.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease; lumbar fusion without decompression",
      "Logic": "AND among regularly scheduled appointments, follow-up evaluation, and at least two treatment modalities; OR among the listed treatment modalities",
      "Threshold": "Analgesics/steroids/gabapentinoids/NSAIDs and provider-directed exercise each for at least 12 consecutive months when used; at least 2 modalities required",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Supervised treatment records showing scheduled visits, follow-up evaluations, therapies attempted, duration, adherence, and response. Qualifying modalities include medications, provider-directed exercise, same-level epidural steroid injections or selective nerve root blocks, and facet injections/medial branch blocks/radiofrequency ablations.",
      "Source text": "CMM-609.5: Structured physician-supervised, multi-modal, nonoperative management."
    },
    {
      "Criterion ID": "22",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show either qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity; lumbar fusion without decompression",
      "Logic": "OR between coronal plane deformity and sagittal imbalance; AND with all other criteria under this indication",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": null,
      "Document required": "Imaging and measurements documenting Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis, or pelvic incidence-lumbar lordosis.",
      "Source text": "CMM-609.5: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "23",
      "Criterion": "For adult symptomatic degenerative spinal deformity, there must be less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs or a provider-directed exercise program, unless contraindicated.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity; lumbar fusion without decompression",
      "Logic": "OR between medication management and provider-directed exercise program; AND with all other criteria under this indication",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment is not required when contraindicated.",
      "Document required": "Treatment records documenting therapies, duration, adherence, response, and contraindications.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either listed treatment for at least three consecutive months."
    },
    {
      "Criterion ID": "24",
      "Criterion": "For adult symptomatic degenerative spinal deformity, there must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity; lumbar fusion without decompression",
      "Logic": "AND with all other criteria under this indication",
      "Threshold": null,
      "Exception/Exclusion": "Examples include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment and documentation that significant disorders are absent or managed.",
      "Source text": "CMM-609.5: Absence of unmanaged significant mental and/or behavioral health disorders."
    },
    {
      "Criterion ID": "25",
      "Criterion": "For the non-decompression pathway, documentation of nicotine-free status must show either that the individual is a never-smoker or that the individual has abstained from smoking, smokeless tobacco, and/or nicotine replacement therapy for at least six weeks before surgery with normal objective cotinine testing.",
      "Condition/Indication": "All applicable CMM-609.5 indications",
      "Logic": "OR between never-smoker status and qualifying abstinence with testing; AND with the applicable indication criteria",
      "Threshold": "Nicotine abstinence ≥6 weeks before planned surgery; cotinine within the normal range for the testing method and laboratory",
      "Exception/Exclusion": null,
      "Document required": "Smoking and nicotine-use history, plus serum, urine, or saliva cotinine test results when abstinence rather than never-smoker status is used.",
      "Source text": "CMM-609.5: Documentation of nicotine-free status."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column lumbar osteotomy must be performed in addition to fusion.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have occurred at least six months before the planned surgery.",
    "The applicable lumbar fusion pathway must be satisfied: CMM-609.4 when decompression is performed or CMM-609.5 when decompression is not performed.",
    "When instability is created or identified intraoperatively under the actual-instability pathway, the specified preoperative imaging criteria are not required.",
    "For planned complete or partial corpectomy under anticipated iatrogenic instability, removal of osteophytes alone does not satisfy the corpectomy criterion."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S4  
S8  
S10  
S12

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The three-column lumbar osteotomy must be performed in addition to fusion for either a fixed sagittal plane deformity requiring more than 30 degrees of correction or a large, fixed coronal deformity greater than 60 degrees that is amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-column osteotomy",
      "Logic": "AND; either deformity indication must be met",
      "Threshold": "Fixed sagittal deformity requiring >30° correction OR fixed coronal deformity >60°",
      "Exception/Exclusion": "None stated",
      "Document required": "Operative plan and imaging documenting the fixed sagittal or coronal deformity, required degree of correction, and, for coronal deformity, that it is amenable to asymmetric osteotomy; documentation that fusion is also planned.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: medically necessary in addition to fusion for a fixed sagittal plane deformity requiring >30° correction or a large, fixed coronal deformity >60° amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND",
      "Threshold": "Prior fusion performed at least 6 months prior",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation of the prior adjacent-level lumbar fusion and its date.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The applicable lumbar fusion-with-decompression criteria must be met when decompression, whether indirect or direct, is performed.",
      "Condition/Indication": "Adjacent segment disease with lumbar fusion and decompression",
      "Logic": "AND with Criterion 2 and the osteotomy criteria; one applicable CMM-609.4 indication pathway must be satisfied",
      "Threshold": "Varies by indication; see subcriteria below",
      "Exception/Exclusion": "If fusion is performed without decompression, the CMM-609.5 pathway applies instead.",
      "Document required": "Documentation identifying the applicable CMM-609.4 indication, candidacy for lumbar decompression or corpectomy when required, imaging, symptoms, treatment history, mental/behavioral health status, and nicotine-free status as applicable.",
      "Source text": "CMM-609.6: criteria must be met in the applicable procedure-specific section, including CMM-609.4. CMM-609.4 states lumbar fusion with decompression is medically necessary for any listed condition when all associated criteria are met."
    },
    {
      "Criterion ID": "3A",
      "Criterion": "For actual instability, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608, and imaging must show one of the specified instability findings.",
      "Condition/Indication": "Actual instability",
      "Logic": "AND; candidate status plus any one imaging finding",
      "Threshold": "Translational alignment difference >3 mm; or Meyerding Grade II or higher; Grade III or higher with ≥50% anterior slippage; facet excision >50% bilaterally or ≥75% of one facet",
      "Exception/Exclusion": "When instability is created or identified intraoperatively, the specified preoperative imaging criteria are not required.",
      "Document required": "CMM-608 candidacy documentation and imaging demonstrating one of the following: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis meeting the specified grade/progression, pain, or multilevel spondylolysis criteria; postoperative instability from facet excision; pars fracture; or iatrogenic spondylolisthesis after prior decompression.",
      "Source text": "CMM-609.4: Actual Instability."
    },
    {
      "Criterion ID": "3B",
      "Criterion": "For anticipated iatrogenic instability, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608 and the planned procedure must create instability through one of the specified mechanisms.",
      "Condition/Indication": "Anticipated iatrogenic instability",
      "Logic": "AND; candidate status plus any one instability mechanism",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of one facet; complete or partial corpectomy removing at least one-third of the vertebral body",
      "Exception/Exclusion": "Osteophyte removal alone is not considered the specified corpectomy criterion.",
      "Document required": "Operative plan documenting decompression and the anticipated disruption of posterior elements, pars removal requiring stabilization, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or complete/partial corpectomy.",
      "Source text": "CMM-609.4: Anticipated Iatrogenic Instability."
    },
    {
      "Criterion ID": "3C",
      "Criterion": "For adult symptomatic degenerative spinal deformity, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608 and imaging must demonstrate a qualifying coronal or sagittal deformity.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "AND; candidate status plus either a qualifying coronal or sagittal deformity",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": "None stated",
      "Document required": "CMM-608 candidacy documentation and imaging showing either coronal deformity with Cobb angle >30°, asymmetric disc collapse causing symptomatic foraminal narrowing, or global coronal imbalance; or sagittal imbalance with sagittal vertebral axis >8 cm or PI-LL >15°.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "3D",
      "Criterion": "For initial disc herniation, the individual must be a candidate for initial primary lumbar discectomy and advanced imaging must show one of the specified disc herniation circumstances.",
      "Condition/Indication": "Initial disc herniation",
      "Logic": "AND; candidate status plus any one imaging finding",
      "Threshold": "None stated",
      "Exception/Exclusion": "Applicable only when the adjacent-segment presentation is an initial disc herniation meeting the listed criteria.",
      "Document required": "Documentation supporting candidacy for initial primary lumbar discectomy and advanced imaging showing primary extraforaminal L5-S1 herniation where a far-lateral approach is not feasible due to iliac wings, primary foraminal herniation requiring facet resection that will cause instability, or lumbar herniation at the spinal cord level due to a low-lying conus medullaris.",
      "Source text": "CMM-609.4: Initial Disc Herniation."
    },
    {
      "Criterion ID": "3E",
      "Criterion": "For recurrent disc herniation, the individual must be a candidate for repeat lumbar discectomy and imaging must show anterolisthesis at the requested level resulting in dynamic instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Recurrent disc herniation",
      "Logic": "AND; candidate status plus either imaging finding",
      "Threshold": "Translational alignment difference >3 mm between views; or Meyerding Grade II or higher",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation of candidacy for repeat lumbar discectomy and imaging showing anterolisthesis at the requested level with dynamic instability on flexion-extension or supine/upright comparison, or Meyerding Grade II or higher spondylolisthesis.",
      "Source text": "CMM-609.4: Recurrent Disc Herniation."
    },
    {
      "Criterion ID": "3F",
      "Criterion": "For second or greater recurrent disc herniation, the individual must be a candidate for repeat lumbar discectomy.",
      "Condition/Indication": "Second or greater recurrent disc herniation",
      "Logic": "AND",
      "Threshold": "Second or greater recurrence",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation supporting the second or greater recurrent herniation and candidacy for repeat lumbar discectomy.",
      "Source text": "CMM-609.4: Second or Greater Recurrent Disc Herniation."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The applicable lumbar fusion-without-decompression criteria must be met when decompression is not performed.",
      "Condition/Indication": "Adjacent segment disease with lumbar fusion without decompression",
      "Logic": "AND with Criterion 2 and the osteotomy criteria; one applicable CMM-609.5 indication pathway must be satisfied",
      "Threshold": "Varies by indication; see subcriteria below",
      "Exception/Exclusion": "If decompression is performed, the CMM-609.4 pathway applies instead.",
      "Document required": "Documentation identifying the applicable CMM-609.5 indication, imaging, symptoms, conservative treatment, mental/behavioral health status, and nicotine-free status.",
      "Source text": "CMM-609.6: criteria must be met in the applicable procedure-specific section, including CMM-609.5. CMM-609.5 states lumbar fusion without decompression is medically necessary for any listed condition when all associated criteria are met."
    },
    {
      "Criterion ID": "4A",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, imaging must show instability or Meyerding Grade II or higher spondylolisthesis; the individual must have significant daily pain with functional impairment, inadequate improvement after conservative treatment, and no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis",
      "Logic": "AND; imaging criterion plus symptoms plus failed conservative treatment plus mental/behavioral health criterion",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher; conservative treatment ≥3 consecutive months",
      "Exception/Exclusion": "Conservative treatment may be contraindicated. The imaging criterion is either dynamic instability or Meyerding Grade II or higher.",
      "Document required": "Imaging; documentation of daily clinically significant pain and functional impairment; records showing less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids and/or NSAIDs, or a provider-directed exercise program for at least 3 consecutive months; and documentation that significant mental/behavioral health disorders are not unmanaged.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": "4B",
      "Criterion": "For spondylolisthesis with spondylolysis, imaging must show one specified finding; the individual must have significant daily pain with functional impairment, inadequate improvement after conservative treatment, and no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis",
      "Logic": "AND; any one imaging finding plus symptoms plus failed conservative treatment plus mental/behavioral health criterion",
      "Threshold": "Meyerding Grade I-II with progression; Grade III or higher with ≥50% anterior slippage or progression; conservative treatment ≥3 consecutive months",
      "Exception/Exclusion": "Conservative treatment may be contraindicated.",
      "Document required": "Plain x-rays demonstrating Grade I or II with progression, Grade III or higher with ≥50% anterior slippage or progression, progressive spinal pain without confirmatory progression imaging, or multilevel spondylolysis; documentation of significant daily pain and functional impairment; conservative treatment records for at least 3 consecutive months; and mental/behavioral health assessment.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": "4C",
      "Criterion": "For discogenic lower back pain or degenerative disc disease, imaging must show moderate to severe single-level degeneration; pain must be chronic and unremitting for at least one year; symptoms must cause significant daily functional impairment; structured physician-supervised multimodal care must have been provided with inadequate improvement after at least two specified treatments; and no unmanaged significant mental or behavioral health disorder may be present.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND; all listed requirements",
      "Threshold": "Single level; pain/disability ≥1 year; medication and exercise treatment ≥12 consecutive months when selected",
      "Exception/Exclusion": "For the two conservative treatments, treatment may be contraindicated. At least two listed modalities must show less than clinically meaningful improvement.",
      "Document required": "Plain x-rays and CT/MRI; documentation of chronic unremitting discogenic axial pain and disability for at least one year; daily functional impairment; regularly scheduled physician-supervised appointments and follow-up; failure of at least two of prescription medications for at least 12 months, provider-directed exercise for at least 12 months, same-level epidural steroid injection/selective nerve root block, or facet injection/medial branch block/radiofrequency ablation; and mental/behavioral health assessment.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": "4D",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show a qualifying coronal or sagittal deformity; conservative treatment must provide less than clinically meaningful improvement for at least 3 consecutive months; and no unmanaged significant mental or behavioral health disorder may be present.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "AND; imaging plus failed conservative treatment plus mental/behavioral health criterion",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; PI-LL >15°; conservative treatment ≥3 consecutive months",
      "Exception/Exclusion": "Conservative treatment may be contraindicated.",
      "Document required": "Imaging showing Cobb angle >30°, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis >8 cm, or PI-LL >15°; documentation of inadequate response to prescription medications or provider-directed exercise for at least 3 consecutive months; and mental/behavioral health assessment.",
      "Source text": "CMM-609.5: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "5",
      "Criterion": "Nicotine-free status must be documented for the lumbar fusion indication when required by the applicable CMM-609.4 or CMM-609.5 pathway.",
      "Condition/Indication": "Lumbar fusion with or without decompression",
      "Logic": "AND; either nicotine-free-status option must be documented",
      "Threshold": "No nicotine use for at least 6 weeks before surgery when the abstinence option is used",
      "Exception/Exclusion": "A never-smoker satisfies the criterion without the 6-week abstinence/testing requirement.",
      "Document required": "Either documentation that the individual is a never-smoker, or documentation of abstinence from smoking, smokeless tobacco, and/or nicotine replacement therapy for at least 6 weeks before surgery, validated by serum, urinary, or saliva cotinine testing within the normal range for the applicable test and laboratory.",
      "Source text": "CMM-609.4 and CMM-609.5: Documentation of nicotine-free status."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy must be performed in addition to fusion.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have occurred at least 6 months before the requested procedure.",
    "The applicable fusion criteria depend on whether decompression is performed: CMM-609.4 for fusion with decompression or CMM-609.5 for fusion without decompression.",
    "When instability is created or identified intraoperatively under the actual-instability pathway, the specified preoperative imaging criteria are not required.",
    "Where conservative treatment is required, the policy allows an exception when the treatment is contraindicated."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S12
S8
S10
S4

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression",
    "CMM-609.2: Osteotomy"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": 1,
      "Criterion": "The three-column lumbar osteotomy must be performed in addition to fusion for a fixed sagittal plane deformity requiring more than 30 degrees of correction, or for a large fixed coronal deformity greater than 60 degrees amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "ALL criteria required; deformity indication is sagittal OR coronal",
      "Threshold": "Fixed sagittal deformity requiring >30° correction; OR fixed coronal deformity >60°",
      "Exception/Exclusion": "None stated",
      "Document required": "Operative plan and imaging documenting that the osteotomy will be performed in addition to fusion and demonstrating the type and magnitude of the fixed spinal deformity and planned correction.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: medically necessary in addition to fusion for a fixed sagittal plane deformity requiring >30° correction or a large, fixed coronal deformity >60° amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": 2,
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the planned procedure.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "Required",
      "Threshold": "≥6 months since prior adjacent-level lumbar fusion",
      "Exception/Exclusion": "None stated",
      "Document required": "Prior operative report or medical records documenting the date and level(s) of the adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Adjacent Segment Disease: the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": 3,
      "Criterion": "Criteria must be met under the applicable lumbar fusion pathway: fusion with decompression or fusion without decompression.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "ALL adjacent-segment criteria required; applicable pathway is decompression OR without decompression",
      "Threshold": "None",
      "Exception/Exclusion": "The applicable pathway depends on whether decompression is performed.",
      "Document required": "Clinical documentation identifying whether decompression is planned and supporting all criteria under CMM-609.4 or CMM-609.5.",
      "Source text": "CMM-609.6: Lumbar fusion for adjacent segment disease is medically necessary when all criteria are met, including criteria in the applicable procedure-specific section: CMM-609.4 or CMM-609.5."
    },
    {
      "Criterion ID": 4,
      "Criterion": "For lumbar fusion with decompression, the individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Condition/Indication": "Adjacent Segment Disease; Lumbar Fusion with Decompression",
      "Logic": "Required when the applicable pathway is fusion with decompression",
      "Threshold": "None",
      "Exception/Exclusion": "None stated",
      "Document required": "Clinical evaluation and documentation supporting candidacy for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Source text": "CMM-609.4: Actual Instability, Anticipated Iatrogenic Instability, Adult Symptomatic Degenerative Spinal Deformity, and Initial Disc Herniation require candidacy for lumbar decompression or lumbar corpectomy per CMM-608."
    },
    {
      "Criterion ID": 5,
      "Criterion": "For fusion with decompression due to actual instability, imaging must demonstrate one of the following: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis meeting the specified progression, grade/slippage, progressive pain, or multilevel spondylolysis criteria; postoperative instability from facet excision exceeding 50% bilaterally or at least 75% of one facet; pars fracture; or iatrogenic spondylolisthesis after prior decompression.",
      "Condition/Indication": "Actual Instability",
      "Logic": "Any one imaging/instability condition; all associated criteria for the selected condition required",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher; Grade III or higher with ≥50% anterior slippage; facet excision >50% bilaterally or ≥75% of a single facet",
      "Exception/Exclusion": "If instability is created or identified intraoperatively, the imaging criteria are not required; see anticipated iatrogenic instability.",
      "Document required": "Flexion-extension or supine/upright radiographs, advanced imaging as applicable, documentation of spondylolisthesis grade and slippage, facet resection, pars fracture, or prior decompression-related iatrogenic spondylolisthesis.",
      "Source text": "CMM-609.4: Actual Instability imaging findings and criteria exception for instability created or identified intraoperatively."
    },
    {
      "Criterion ID": 6,
      "Criterion": "For anticipated iatrogenic instability, the planned decompression must be expected to create instability through facet excision exceeding 50% bilaterally or at least 75% of one facet, pars interarticularis removal requiring fusion, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or complete/partial corpectomy removing at least one-third of the vertebral body.",
      "Condition/Indication": "Anticipated Iatrogenic Instability",
      "Logic": "Any one condition",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of one facet; corpectomy removal ≥ one-third of vertebral body; Meyerding Grade I or higher",
      "Exception/Exclusion": "Corpectomy criterion does not apply to resection of osteophytes alone.",
      "Document required": "Operative plan describing the anticipated posterior-element, pars, facet, or vertebral-body disruption and the need for fusion to stabilize the spine.",
      "Source text": "CMM-609.4: Anticipated iatrogenic instability criteria."
    },
    {
      "Criterion ID": 7,
      "Criterion": "For fusion with decompression due to adult symptomatic degenerative spinal deformity, imaging must demonstrate a coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "Coronal deformity OR sagittal imbalance; each category may be met by any listed finding",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": "None stated",
      "Document required": "Standing spinal radiographs or other imaging documenting Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertical axis, or pelvic incidence-lumbar lordosis measurement.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity imaging criteria."
    },
    {
      "Criterion ID": 8,
      "Criterion": "For fusion with decompression due to initial disc herniation, the individual must be a candidate for initial primary lumbar discectomy and advanced imaging must show a qualifying disc herniation.",
      "Condition/Indication": "Initial Disc Herniation",
      "Logic": "Both candidacy and imaging required; imaging may show any one listed finding",
      "Threshold": "None",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation supporting candidacy for initial primary lumbar discectomy under CMM-606.2 and advanced imaging showing primary extraforaminal L5-S1 herniation where a far-lateral approach is not feasible due to iliac wings, primary foraminal herniation requiring facet resection causing instability, or primary lumbar herniation at the spinal-cord level due to low-lying conus medullaris.",
      "Source text": "CMM-609.4: Initial Disc Herniation."
    },
    {
      "Criterion ID": 9,
      "Criterion": "For fusion with decompression due to recurrent disc herniation, the individual must be a candidate for repeat lumbar discectomy and imaging must show anterolisthesis at the requested level causing dynamic instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Recurrent Disc Herniation",
      "Logic": "All criteria required; instability finding is dynamic instability OR Meyerding Grade II or higher",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation supporting candidacy for repeat lumbar discectomy under CMM-606.3 and imaging documenting anterolisthesis with the qualifying instability or grade.",
      "Source text": "CMM-609.4: Recurrent Disc Herniation."
    },
    {
      "Criterion ID": 10,
      "Criterion": "For second or greater recurrent disc herniation, the individual must be a candidate for repeat lumbar discectomy.",
      "Condition/Indication": "Second or Greater Recurrent Disc Herniation",
      "Logic": "Required",
      "Threshold": "Second or greater recurrence",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation supporting the number of recurrences and candidacy for repeat lumbar discectomy under CMM-606.3.",
      "Source text": "CMM-609.4: Second or Greater Recurrent Disc Herniation."
    },
    {
      "Criterion ID": 11,
      "Criterion": "For fusion without decompression due to degenerative spondylolisthesis without spondylolysis, imaging must show dynamic instability or Meyerding Grade II or higher spondylolisthesis; the individual must have significant daily pain causing clinically significant functional impairment; and there must be less than clinically meaningful improvement with prescription-strength medications or a provider-directed exercise program.",
      "Condition/Indication": "Degenerative Spondylolisthesis without Spondylolysis",
      "Logic": "All criteria required; imaging is instability OR Meyerding Grade II or higher; conservative treatment is medications OR exercise",
      "Threshold": "Translational difference >3 mm; Meyerding Grade II or higher; conservative treatment for ≥3 consecutive months",
      "Exception/Exclusion": "Medication or exercise treatment criterion applies unless contraindicated.",
      "Document required": "Imaging reports; documentation of daily pain and functional impairment; treatment records showing medication and/or provider-directed exercise with less than clinically meaningful improvement for at least 3 consecutive months; documentation that significant unmanaged mental or behavioral health disorders are absent; nicotine-free documentation.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": 12,
      "Criterion": "For fusion without decompression due to spondylolisthesis with spondylolysis, imaging must show one qualifying finding: Meyerding Grade I or II with progression on plain radiographs; Meyerding Grade III or higher with at least 50% anterior slippage or radiographic progression; progressive spinal pain without confirmatory imaging of progression; or multilevel spondylolysis.",
      "Condition/Indication": "Spondylolisthesis with Spondylolysis",
      "Logic": "Any one imaging/clinical finding; all associated elements for the selected finding required",
      "Threshold": "Grade III or higher; ≥50% anterior slippage",
      "Exception/Exclusion": "Progressive spinal pain may qualify without confirmatory imaging showing progression.",
      "Document required": "Plain radiographs and clinical records documenting the spondylolisthesis grade, anterior slippage, progression, progressive spinal pain, or multilevel spondylolysis.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": 13,
      "Criterion": "For fusion without decompression due to spondylolisthesis with spondylolysis, the individual must have significant daily pain causing clinically significant functional impairment, less than clinically meaningful improvement with prescription-strength medications or a provider-directed exercise program, absence of unmanaged significant mental or behavioral health disorders, and documented nicotine-free status.",
      "Condition/Indication": "Spondylolisthesis with Spondylolysis",
      "Logic": "All criteria required; conservative treatment is medications OR exercise",
      "Threshold": "Conservative treatment for ≥3 consecutive months; nicotine abstinence ≥6 weeks if applicable",
      "Exception/Exclusion": "Medication or exercise treatment criterion applies unless contraindicated.",
      "Document required": "Pain and functional-impact documentation; treatment records; mental and behavioral health assessment; documentation of never-smoking status or objective cotinine testing after at least 6 weeks without smoking, smokeless tobacco, or nicotine replacement therapy.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": 14,
      "Criterion": "For fusion without decompression due to discogenic lower back pain or degenerative disc disease, imaging must show moderate to severe single-level disc degeneration, and the individual must have chronic unremitting discogenic axial low back pain with associated disability secondary to single-level lumbar DDD for at least one year.",
      "Condition/Indication": "Discogenic Lower Back Pain/Degenerative Disc Disease",
      "Logic": "Both imaging and chronicity criteria required",
      "Threshold": "Pain and disability for ≥1 year",
      "Exception/Exclusion": "Single-level disease is required.",
      "Document required": "Plain radiographs and advanced imaging such as CT or MRI documenting moderate to severe single-level degeneration; clinical records documenting chronic unremitting discogenic axial pain and associated disability for at least one year.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": 15,
      "Criterion": "For discogenic lower back pain or DDD, the individual must have significant daily pain with clinically significant functional impairment and structured physician-supervised multimodal nonoperative care that includes regularly scheduled appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two specified treatments.",
      "Condition/Indication": "Discogenic Lower Back Pain/Degenerative Disc Disease",
      "Logic": "All care components required; at least two treatment modalities required",
      "Threshold": "Medication and provider-directed exercise must each be for ≥12 consecutive months when used",
      "Exception/Exclusion": "Medication or exercise treatment applies unless contraindicated.",
      "Document required": "Office visit and follow-up records; functional impairment documentation; records for at least two of prescription medications, provider-directed exercise, same-level epidural steroid injections/selective nerve root blocks, or facet injections/medial branch blocks/radiofrequency ablations, including treatment duration and response; documentation that unmanaged significant mental or behavioral health disorders are absent; nicotine-free documentation.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": 16,
      "Criterion": "For fusion without decompression due to adult symptomatic degenerative spinal deformity, imaging must demonstrate qualifying coronal plane deformity or sagittal imbalance, with less than clinically meaningful improvement after medications or provider-directed exercise.",
      "Condition/Indication": "Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "Imaging is coronal deformity OR sagittal imbalance; conservative treatment is medications OR exercise; all other associated criteria required",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°; conservative treatment for ≥3 consecutive months",
      "Exception/Exclusion": "Medication or exercise treatment applies unless contraindicated.",
      "Document required": "Imaging measurements and reports; treatment records documenting less than clinically meaningful improvement; documentation of absence of unmanaged significant mental or behavioral health disorders; nicotine-free documentation.",
      "Source text": "CMM-609.5: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": 17,
      "Criterion": "For applicable lumbar fusion pathways, nicotine-free status must be documented.",
      "Condition/Indication": "All applicable fusion indications",
      "Logic": "Either never-smoker status OR abstinence with objective cotinine validation",
      "Threshold": "No smoking, smokeless tobacco, or nicotine replacement therapy for ≥6 weeks before surgery",
      "Exception/Exclusion": "A documented never-smoker satisfies the criterion without the 6-week abstinence testing pathway.",
      "Document required": "Documentation that the individual is a never-smoker, or objective serum, urinary, or saliva cotinine testing showing results within the normal range for the testing method and laboratory after at least 6 weeks of abstinence.",
      "Source text": "CMM-609.4 and CMM-609.5: Documentation of nicotine-free status."
    },
    {
      "Criterion ID": 18,
      "Criterion": "For applicable lumbar fusion pathways, significant unmanaged mental or behavioral health disorders must be absent.",
      "Condition/Indication": "Lumbar Fusion without Decompression indications",
      "Logic": "Required",
      "Threshold": "None",
      "Exception/Exclusion": "Examples listed include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment or clinical documentation demonstrating absence of unmanaged significant disorders.",
      "Source text": "CMM-609.5: Absence of unmanaged significant mental and/or behavioral health disorders."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy is medically necessary only in addition to fusion.",
    "The adjacent segment disease pathway requires the prior adjacent-level lumbar fusion to have occurred at least 6 months previously.",
    "The applicable lumbar fusion criteria are those for fusion with decompression or fusion without decompression.",
    "If instability is created or identified intraoperatively, the actual-instability imaging criteria are not required.",
    "For anticipated iatrogenic instability from corpectomy, removal of at least one-third of the vertebral body is required; osteophyte resection alone does not qualify.",
    "Nicotine-free status may be documented by never-smoker status or by at least 6 weeks of abstinence validated with objective cotinine testing."
  ]
}

Query: Esophagogastroduodenoscopy, flexible, transoral; with deployment of intragastric bariatric balloon Class 3 obesity

S2  
S5  
S7  
S20  
S40  
S43

{
  "Query": {
    "Condition": "Class 3 obesity",
    "CPT": "43290",
    "Procedure_name": "Esophagogastroduodenoscopy, flexible, transoral; with deployment of intragastric bariatric balloon"
  },
  "Payer": "Cigna",
  "Prior auth required": "Unsure",
  "Policy Name": "bariatric-surgery-cs",
  "Referred Sections": [
    "Coverage Rationale",
    "Applicable Codes",
    "Obesity",
    "Intragastric Balloon",
    "Transoral Endoscopic Surgery"
  ],
  "Medical Necessity Criteria": [],
  "Non-Indications": [
    {
      "Procedure": "Intragastric balloon",
      "Indication": "Treatment of obesity",
      "Determination": "Unproven and not medically necessary due to insufficient evidence of efficacy.",
      "Source text": "The following procedures are unproven and not medically necessary for treating obesity due to insufficient evidence of efficacy: Bariatric interventions for the treatment of obesity, including... Transoral endoscopic surgery, including... Intragastric balloon."
    }
  ],
  "Important criteria & exceptions": [
    {
      "Criterion": "The policy discusses evidence for intragastric balloons but does not establish medical-necessity criteria or an exception for coverage.",
      "Exception/Exclusion": "Class 3 obesity does not override the policy classification of intragastric balloon treatment as unproven and not medically necessary.",
      "Source text": "There is mixed evidence regarding the long-term efficacy and safety of IGBs and their use in obesity; additional well-designed RCTs and long-term data are warranted."
    },
    {
      "Criterion": "Listing CPT 43290 in the applicable codes section does not establish coverage.",
      "Exception/Exclusion": "The policy states that inclusion of a code does not imply that the service is covered or non-covered, nor does it guarantee claim payment.",
      "Source text": "Listing of a code in this policy does not imply that the service described by the code is a covered or non-covered health service... The inclusion of a code does not imply any right to reimbursement or guarantee claim payment."
    }
  ]
}

Query: Bariatric surgery Bariatric surgery and specific obesity-related services Obesity (Class 3)

S2
S5
S6
S7
S9
S10
S11
S12
S13
S14
S15
S16
S17
S18
S19
S20
S21
S22
S23
S24
S26
S33
S34
S35
S36
S37
S39
S40
S45

{
  "Query": {
    "Condition": "Obesity (Class 3)",
    "CPT": "43644",
    "Procedure_name": "Bariatric surgery Bariatric surgery and specific obesity-related services"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "bariatric-surgery-cs",
  "Referred Sections": [
    "Coverage Rationale",
    "Applicable Codes",
    "Bariatric Surgical Procedures",
    "Obesity"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": 1,
      "Criterion": "The requested procedure must be gastric bypass, including robotic-assisted gastric bypass, which is a proven and medically necessary bariatric procedure for treating obesity.",
      "Condition/Indication": "Obesity",
      "Logic": "Required",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation identifying the planned procedure as gastric bypass and supporting treatment of obesity.",
      "Source text": "The following bariatric surgical procedures are proven and medically necessary for treating obesity: ... Gastric bypass (includes robotic-assisted gastric bypass). CPT 43644 is laparoscopic gastric bypass with Roux-en-Y gastroenterostomy."
    },
    {
      "Criterion ID": 2,
      "Criterion": "The individual must be an adult aged 18 years or older.",
      "Condition/Indication": "Adult bariatric surgery",
      "Logic": "AND with all other adult criteria",
      "Threshold": "Age >= 18 years",
      "Exception/Exclusion": "Individuals aged 12 to 17 are subject to separate adolescent criteria.",
      "Document required": "Medical record documenting the individual's date of birth or age.",
      "Source text": "In adults aged 18 years or older, bariatric surgery ... is proven and medically necessary when all the following criteria are met."
    },
    {
      "Criterion ID": 3,
      "Criterion": "The individual must have a BMI of at least 40 kg/m2.",
      "Condition/Indication": "Adult obesity; Class III obesity",
      "Logic": "OR with Criterion 4",
      "Threshold": "BMI >= 40 kg/m2",
      "Exception/Exclusion": "For individuals of Asian descent, BMI >= 37.5 kg/m2 meets this pathway.",
      "Document required": "Current medical record documenting height, weight, calculated BMI, and date of measurement; ethnicity documentation when applying the Asian-descent threshold.",
      "Source text": "One of the following: Body Mass Index (BMI) of >= 40 kg/m2 (or BMI >= 37.5 kg/m2 in individuals of Asian descent)."
    },
    {
      "Criterion ID": 4,
      "Criterion": "The individual must have a BMI from 35 to 39.9 kg/m2 and at least one qualifying obesity-related comorbidity.",
      "Condition/Indication": "Adult obesity with qualifying comorbidity",
      "Logic": "OR with Criterion 3; BMI range AND at least one comorbidity",
      "Threshold": "BMI >= 35 and <= 39.9 kg/m2; Asian-descent BMI >= 32.5 and <= 37.4 kg/m2",
      "Exception/Exclusion": "This pathway requires one or more of the listed comorbidities.",
      "Document required": "Current BMI documentation and medical records confirming at least one qualifying comorbidity.",
      "Source text": "BMI of >= 35 to 39.9 kg/m2 (or BMI >= 32.5-37.4 kg/m2 in individuals of Asian descent) in the presence of one or more of the following comorbidities."
    },
    {
      "Criterion ID": 5,
      "Criterion": "A qualifying comorbidity may be insulin resistance or type 2 diabetes.",
      "Condition/Indication": "Adult obesity with metabolic comorbidity",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Medical documentation confirming insulin resistance or type 2 diabetes.",
      "Source text": "Insulin resistance or type 2 diabetes."
    },
    {
      "Criterion ID": 6,
      "Criterion": "A qualifying comorbidity may be cardiovascular disease, including history of stroke or myocardial infarction, poorly controlled hypertension, coronary artery disease, or hyperlipidemia.",
      "Condition/Indication": "Adult obesity with cardiovascular comorbidity",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": "For poorly controlled hypertension: systolic blood pressure > 140 mm Hg or diastolic blood pressure >= 90 mm Hg despite pharmacotherapy",
      "Exception/Exclusion": "Hypertension must be poorly controlled despite pharmacotherapy.",
      "Document required": "Relevant medical records, including cardiovascular diagnoses, blood pressure readings, medication history, and documentation of treatment response where applicable.",
      "Source text": "Cardiovascular disease [e.g., history of stroke and/or myocardial infarction, poorly controlled hypertension (systolic blood pressure greater than 140 mm Hg or diastolic blood pressure 90 mm Hg or greater, despite pharmacotherapy), coronary artery disease, hyperlipidemia]."
    },
    {
      "Criterion ID": 7,
      "Criterion": "A qualifying comorbidity may be a history of cardiomyopathy.",
      "Condition/Indication": "Adult obesity with cardiac comorbidity",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Medical documentation confirming a history of cardiomyopathy.",
      "Source text": "History of cardiomyopathy."
    },
    {
      "Criterion ID": 8,
      "Criterion": "A qualifying comorbidity may be obstructive sleep apnea confirmed by polysomnography.",
      "Condition/Indication": "Adult obesity with obstructive sleep apnea",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": "Apnea-Hypopnea Index or Respiratory Disturbance Index >= 30",
      "Exception/Exclusion": "Confirmation by polysomnography is required.",
      "Document required": "Polysomnography report documenting obstructive sleep apnea and an Apnea-Hypopnea Index or Respiratory Disturbance Index of at least 30.",
      "Source text": "Obstructive Sleep Apnea confirmed on polysomnography with an Apnea-Hypopnea Index or Respiratory Disturbance Index of >= 30."
    },
    {
      "Criterion ID": 9,
      "Criterion": "A qualifying comorbidity may be evidence of Metabolic Dysfunction–Associated Steatotic Liver Disease.",
      "Condition/Indication": "Adult obesity with liver disease",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Medical documentation providing evidence of Metabolic Dysfunction–Associated Steatotic Liver Disease.",
      "Source text": "Evidence of Metabolic Dysfunction–Associated Steatotic Liver Disease."
    },
    {
      "Criterion ID": 10,
      "Criterion": "A qualifying comorbidity may be idiopathic intracranial hypertension, also known as pseudotumor cerebri.",
      "Condition/Indication": "Adult obesity with neurologic comorbidity",
      "Logic": "OR with other qualifying comorbidities under Criterion 4",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Medical documentation confirming idiopathic intracranial hypertension or pseudotumor cerebri.",
      "Source text": "Idiopathic intracranial hypertension (pseudotumor cerebri)."
    },
    {
      "Criterion ID": 11,
      "Criterion": "The individual must complete a preoperative evaluation that includes a detailed weight history and dietary and physical activity patterns, and must undergo a psychosocial-behavioral evaluation by a professionally recognized behavioral health provider.",
      "Condition/Indication": "Adult preoperative evaluation",
      "Logic": "AND between both evaluations; OR with Criterion 12",
      "Threshold": null,
      "Exception/Exclusion": "The alternative is participation in a multidisciplinary surgical preparatory regimen.",
      "Document required": "Preoperative evaluation documenting detailed weight history, dietary patterns, and physical activity patterns; psychosocial-behavioral evaluation documenting screening and identification of risk factors or potential postoperative challenges.",
      "Source text": "Both of the following: completion of a preoperative evaluation that includes a detailed weight history, along with dietary and physical activity patterns; and psychosocial-behavioral evaluation by an individual ... part of a behavioral health discipline."
    },
    {
      "Criterion ID": 12,
      "Criterion": "The individual may alternatively participate in a multidisciplinary surgical preparatory regimen.",
      "Condition/Indication": "Adult preoperative preparation",
      "Logic": "OR with Criterion 11",
      "Threshold": null,
      "Exception/Exclusion": "This is an alternative to completing both evaluations listed in Criterion 11.",
      "Document required": "Documentation of participation in a multidisciplinary surgical preparatory regimen.",
      "Source text": "or Participation in a Multidisciplinary surgical preparatory regimen."
    },
    {
      "Criterion ID": 13,
      "Criterion": "The bariatric surgery and related services must meet the plan's Center of Excellence requirement.",
      "Condition/Indication": "Coverage and facility requirement",
      "Logic": "AND with applicable medical necessity criteria",
      "Threshold": null,
      "Exception/Exclusion": "Some benefit plans may not cover bariatric surgery or other obesity-related services.",
      "Document required": "Documentation identifying the treating facility or program as meeting the applicable Center of Excellence requirement and confirmation of benefit-plan coverage.",
      "Source text": "There is a Center of Excellence requirement for coverage of bariatric surgery and services. In certain situations, bariatric surgery and other obesity-related services aren’t covered by some benefit plans."
    }
  ],
  "Non-Indications": [
    {
      "Non-indication": "Bariatric surgery as the primary treatment for a condition other than obesity.",
      "Source text": "Bariatric surgery as the primary treatment for any condition other than obesity."
    },
    {
      "Non-indication": "Revisional bariatric surgery for indications other than the listed technical failures or major complications from the initial procedure.",
      "Source text": "Revisional Bariatric Surgery for any other indication than those listed above."
    },
    {
      "Non-indication": "Bariatric artery embolization, gastric electrical stimulation, laparoscopic greater curvature plication, mini-gastric bypass or one-anastomosis gastric bypass, silastic ring vertical gastric bypass, single-anastomosis duodenal switch, transoral endoscopic bariatric procedures, and vagus nerve blocking for treatment of obesity.",
      "Source text": "The following procedures are unproven and not medically necessary for treating obesity due to insufficient evidence of efficacy."
    }
  ],
  "Important criteria & exceptions": [
    "Prior authorization is required for bariatric surgery and specific obesity-related services.",
    "A Center of Excellence requirement applies to coverage of bariatric surgery and services.",
    "Coverage may be excluded by some benefit plans in certain situations.",
    "For CPT 43644, notification/prior authorization is specifically identified for diagnosis code E66.01, among other listed obesity and BMI diagnosis codes.",
    "The adult criteria require age >= 18 years; adolescents aged 12 to 17 are subject to separate criteria requiring Class III obesity or Class II obesity with a qualifying comorbidity and evaluation at or in consultation with a multidisciplinary center focused on severe childhood obesity."
  ]
}

Query: Bariatric surgery Bariatric surgery and specific obesity-related services Class 3 obesity

S2
S3
S5
S7
S8
S10
S11
S26
S28
S33
S51
S54
S55
S57
S59
S62

{
  "Query": {
    "Condition": "Class 3 obesity",
    "CPT": "43644",
    "Procedure_name": "Bariatric surgery Bariatric surgery and specific obesity-related services"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "bariatric-surgery-cs",
  "Referred Sections": [
    "Coverage Rationale",
    "Medical Records Documentation Used for Reviews",
    "Applicable Codes",
    "Obesity",
    "Bariatric Surgical Procedures",
    "Bariatric Surgery in the Adolescent Population",
    "Presurgical Evaluations",
    "Indications for Surgery"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The requested procedure must be a covered bariatric surgical procedure for treating obesity, including gastric bypass with Roux-en-Y gastroenterostomy.",
      "Condition/Indication": "Obesity",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "The policy identifies biliopancreatic diversion/duodenal switch, gastric bypass, adjustable gastric banding in individuals aged 18 years or older, and sleeve gastrectomy as proven and medically necessary procedures.",
      "Document required": "Documentation identifying the requested procedure and whether the request is for an initial procedure, planned two-stage procedure, revision, or removal.",
      "Source text": "“The following bariatric surgical procedures are proven and medically necessary for treating obesity: ... Gastric bypass...”"
    },
    {
      "Criterion ID": "2",
      "Criterion": "For an adult aged 18 years or older, the individual must have a BMI of at least 40 kg/m2.",
      "Condition/Indication": "Adult obesity; Class III obesity",
      "Logic": "OR with Criterion 3",
      "Threshold": "BMI >= 40 kg/m2",
      "Exception/Exclusion": "For individuals of Asian descent, the threshold is BMI >= 37.5 kg/m2.",
      "Document required": "Current height, weight, BMI, and current and two-year BMI history.",
      "Source text": "“BMI of ≥ 40 kg/m2 (or BMI ≥ 37.5 kg/m2 in individuals of Asian descent).”"
    },
    {
      "Criterion ID": "3",
      "Criterion": "For an adult aged 18 years or older, the individual may qualify with a BMI of 35 to 39.9 kg/m2 when one or more specified obesity-related comorbidities is present.",
      "Condition/Indication": "Adult obesity with qualifying comorbidity",
      "Logic": "OR with Criterion 2; AND with at least one listed comorbidity",
      "Threshold": "BMI 35-39.9 kg/m2; Asian descent BMI 32.5-37.4 kg/m2",
      "Exception/Exclusion": "Not required for an adult meeting Criterion 2.",
      "Document required": "BMI documentation and medical records confirming at least one qualifying comorbidity: insulin resistance or type 2 diabetes; cardiovascular disease; history of cardiomyopathy; obstructive sleep apnea confirmed by polysomnography with AHI or RDI >= 30; evidence of metabolic dysfunction-associated steatotic liver disease; or idiopathic intracranial hypertension.",
      "Source text": "“BMI of ≥ 35 to 39.9 kg/m2 ... in the presence of one or more of the following comorbidities.”"
    },
    {
      "Criterion ID": "4",
      "Criterion": "The adult must complete a preoperative evaluation that includes a detailed weight history, dietary patterns, and physical activity patterns.",
      "Condition/Indication": "Adult bariatric surgery evaluation",
      "Logic": "AND with Criterion 5 OR Criterion 6",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Preoperative evaluation; detailed weight history; diet history; physical activity patterns; height, weight, current BMI, and two-year BMI history; comorbidities; treatments tried, failed, or contraindicated, including dates, duration, and reason for discontinuation; recent relevant diagnostic testing; and the physician’s treatment plan.",
      "Source text": "“Completion of a preoperative evaluation that includes a detailed weight history, along with dietary and physical activity patterns.”"
    },
    {
      "Criterion ID": "5",
      "Criterion": "The adult must undergo a psychosocial-behavioral evaluation by a professionally recognized behavioral health provider to identify risk factors or potential postoperative challenges that could contribute to a poor outcome.",
      "Condition/Indication": "Adult bariatric surgery evaluation",
      "Logic": "AND with Criterion 4; alternative pathway to Criterion 6",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Psychosocial-behavioral evaluation report identifying relevant risk factors and potential postoperative challenges.",
      "Source text": "“Psychosocial-behavioral evaluation by an individual, who is professionally recognized as part of a behavioral health discipline...”"
    },
    {
      "Criterion ID": "6",
      "Criterion": "The adult must participate in a multidisciplinary surgical preparatory regimen.",
      "Condition/Indication": "Adult bariatric surgery evaluation",
      "Logic": "OR with the combination of Criteria 4 and 5",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation of participation in the multidisciplinary surgical preparatory regimen, including nutritional consultation.",
      "Source text": "“Participation in a Multidisciplinary surgical preparatory regimen.”"
    },
    {
      "Criterion ID": "7",
      "Criterion": "For an adolescent aged 12 to 17 years, the individual must have Class III obesity.",
      "Condition/Indication": "Adolescent obesity",
      "Logic": "OR with Class II obesity plus a qualifying comorbidity",
      "Threshold": "Class III obesity",
      "Exception/Exclusion": "Applies only to adolescents aged 12 to 17 years.",
      "Document required": "Age, BMI, and obesity classification documented using the applicable adolescent assessment.",
      "Source text": "“In adolescents aged 12 to 17 years ... Class III obesity.”"
    },
    {
      "Criterion ID": "8",
      "Criterion": "An adolescent with Class II obesity may qualify when one or more specified comorbidities is present.",
      "Condition/Indication": "Adolescent Class II obesity with qualifying comorbidity",
      "Logic": "OR with Criterion 7; AND with at least one listed comorbidity",
      "Threshold": "Class II obesity",
      "Exception/Exclusion": "Applies only to adolescents aged 12 to 17 years.",
      "Document required": "Obesity class and medical records confirming at least one qualifying comorbidity: insulin resistance or type 2 diabetes; poorly controlled hypertension despite pharmacotherapy; hyperlipidemia; obstructive sleep apnea confirmed by polysomnography with AHI or RDI >= 30; evidence of metabolic dysfunction-associated steatotic liver disease; or idiopathic intracranial hypertension.",
      "Source text": "“Class II obesity in the presence of one or more of the following comorbidities.”"
    },
    {
      "Criterion ID": "9",
      "Criterion": "An adolescent must receive an evaluation at or in consultation with a multidisciplinary center focused on the surgical treatment of severe childhood obesity.",
      "Condition/Indication": "Adolescent bariatric surgery",
      "Logic": "AND with Criterion 7 or Criterion 8",
      "Threshold": null,
      "Exception/Exclusion": "The center may be an adolescent center accredited by the Metabolic and Bariatric Surgery Accreditation and Quality Improvement Program or one demonstrating similar programmatic components.",
      "Document required": "Multidisciplinary center evaluation or consultation records and the name of the facility where the procedure will be performed.",
      "Source text": "“The individual must also receive an evaluation at or in consultation with a Multidisciplinary center focused on the surgical treatment of severe childhood obesity.”"
    },
    {
      "Criterion ID": "10",
      "Criterion": "A planned two-stage bariatric procedure must meet all specified staged-procedure requirements.",
      "Condition/Indication": "Planned two-stage bariatric surgery",
      "Logic": "AND",
      "Threshold": "Initial BMI >= 50 kg/m2; second stage within 2 years after primary surgery",
      "Exception/Exclusion": "The individual must also meet the applicable medical necessity criteria at the time of the second-stage procedure.",
      "Document required": "Complete staged surgical plan; initial BMI before the first-stage procedure; date of primary bariatric surgery; documentation that the second stage is planned within 2 years; adherence to nutrition and exercise; and documentation that current medical necessity criteria are met.",
      "Source text": "“A planned two-stage procedure is proven and medically necessary when all the following criteria are met.”"
    },
    {
      "Criterion ID": "11",
      "Criterion": "Revisional bariatric surgery is medically necessary only when required because of a technical failure or major complication from the initial procedure.",
      "Condition/Indication": "Revisional bariatric surgery",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Potential qualifying indications include bowel perforation, noncorrectable adjustable gastric band migration or slippage, leak, imaging-confirmed obstruction, staple-line failure, or mechanical adjustable gastric band failure.",
      "Document required": "Date of initial surgery; details of complications; operative and diagnostic records documenting the technical failure or major complication. For band slippage, records must demonstrate attempted manipulation or adjustment.",
      "Source text": "“Revisional Bariatric Surgery ... is proven and medically necessary when due to a technical failure or major complication from the initial procedure.”"
    },
    {
      "Criterion ID": "12",
      "Criterion": "Revisional surgery for uncontrollable reflux related to sleeve gastrectomy requires failure of maximum nonpharmacological and pharmacological management and severe esophagitis confirmed by endoscopy.",
      "Condition/Indication": "Revisional surgery for reflux after sleeve gastrectomy",
      "Logic": "AND",
      "Threshold": "At least 1 month of double-dose proton pump inhibitor, H2 blocker, and/or sucralfate; endoscopic esophagitis grade C or D",
      "Exception/Exclusion": null,
      "Document required": "Records documenting failure of positional, dietary, and behavioral interventions; failure of maximum pharmacological management; medication names and duration; and endoscopy confirming grade C or D esophagitis despite maximum medical management.",
      "Source text": "“Uncontrollable reflux related to sleeve gastrectomy when all the following criteria are met.”"
    },
    {
      "Criterion ID": "13",
      "Criterion": "Removal of an adjustable gastric band and all related components without revisional surgery is medically necessary.",
      "Condition/Indication": "Adjustable gastric band removal",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "The removal must not result in revisional surgery.",
      "Document required": "Procedure request identifying removal of the adjustable gastric band and all related components, and confirming that no revisional surgery is planned.",
      "Source text": "“Removal of an adjustable gastric band and all related components, which does not result in a revisional surgery, is proven and medically necessary.”"
    },
    {
      "Criterion ID": "14",
      "Criterion": "The medical record must identify the facility where the procedure will be performed and the physician’s treatment plan.",
      "Condition/Indication": "Administrative and clinical documentation",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Coverage requires a Center of Excellence for bariatric surgery and services.",
      "Document required": "Name of the facility where the procedure will be performed and the physician’s treatment plan.",
      "Source text": "“There is a Center of Excellence requirement for coverage of bariatric surgery and services.”"
    }
  ],
  "Non-Indications": [
    {
      "Non-indication": "Revisional bariatric surgery for indications other than the listed technical failures or major complications.",
      "Source text": "“Revisional Bariatric Surgery for any other indication than those listed above” is unproven and not medically necessary."
    },
    {
      "Non-indication": "Bariatric surgery as the primary treatment for a condition other than obesity.",
      "Source text": "“Bariatric surgery as the primary treatment for any condition other than obesity” is unproven and not medically necessary."
    },
    {
      "Non-indication": "Bariatric artery embolization, gastric electrical stimulation, laparoscopic greater curvature plication, mini-gastric or one-anastomosis gastric bypass, silastic ring vertical gastric bypass, single-anastomosis duodenal switch, and listed transoral endoscopic procedures.",
      "Source text": "The policy lists these bariatric interventions as unproven and not medically necessary for treating obesity."
    }
  ],
  "Important criteria & exceptions": [
    "Prior authorization is required for CPT 43644.",
    "Coverage requires performance at a Center of Excellence for bariatric surgery and services.",
    "Some benefit plans may exclude bariatric surgery and other obesity-related services.",
    "For Asian individuals, adult BMI thresholds are adjusted to BMI >= 37.5 kg/m2 for the highest-BMI pathway and BMI 32.5-37.4 kg/m2 for the comorbidity pathway.",
    "Adjustable gastric banding is limited under the policy to individuals aged 18 years or older.",
    "For adjustable gastric band slippage, documentation must show that manipulation or adjustment was attempted and failed.",
    "Medical records should include the procedure type and whether the request is initial, planned two-stage, revision, or removal.",
    "For subsequent bariatric surgery, documentation must include the date of the initial surgery and details of complications, if any."
  ]
}

Query: Arthrodesis, Anterior Interbody Technique, Including Minimal Discectomy To Prepare Interspace (Other Than For Decompression); Lumbar Adjacent segment disease

S10  
S12

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22558",
    "Procedure_name": "Arthrodesis, Anterior Interbody Technique, Including Minimal Discectomy To Prepare Interspace (Other Than For Decompression); Lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "ASD-1",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent segment disease",
      "Logic": "AND",
      "Threshold": "At least 6 months before the planned surgery",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation of the prior adjacent-level lumbar fusion procedure and its date.",
      "Source text": "CMM-609.6: Lumbar fusion for adjacent segment disease is medically necessary when all criteria are met, including: 'The prior adjacent-level lumbar fusion was performed at least 6 months prior.'"
    },
    {
      "Criterion ID": "ASD-2",
      "Criterion": "The criteria in the applicable procedure-specific section must be met. For this procedure, the applicable section is CMM-609.5, Lumbar Fusion (Arthrodesis) without Decompression.",
      "Condition/Indication": "Adjacent segment disease; lumbar fusion without decompression",
      "Logic": "AND",
      "Threshold": "None",
      "Exception/Exclusion": "CMM-609.4 may apply when the requested procedure includes decompression; CMM-609.5 applies to fusion without decompression.",
      "Document required": "Clinical and imaging documentation demonstrating that all applicable CMM-609.5 criteria are satisfied.",
      "Source text": "CMM-609.6 requires that 'Criteria have been met in the applicable procedure-specific section,' including CMM-609.5."
    },
    {
      "Criterion ID": "CMM609.5-1",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, imaging at the requested level(s) must demonstrate either dynamic segmental instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis",
      "Logic": "OR between imaging alternatives; AND with all other criteria in this condition category",
      "Threshold": "Difference in translational alignment >3 mm between flexion-extension views or between supine and upright images; alternatively, Meyerding Grade II or higher",
      "Exception/Exclusion": "Applies only when degenerative spondylolisthesis is without spondylolysis.",
      "Document required": "Flexion-extension plain radiographs or comparison of supine and upright images showing the translational difference, or imaging documenting Meyerding Grade II or higher spondylolisthesis.",
      "Source text": "CMM-609.5 lists dynamic instability with a difference in translational alignment between vertebrae '>3mm between views' OR 'Meyerding Grade II or higher spondylolisthesis.'"
    },
    {
      "Criterion ID": "CMM609.5-2",
      "Criterion": "The patient must have significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "All CMM-609.5 condition categories",
      "Logic": "AND",
      "Threshold": "Daily symptoms; impairment may include inability to perform household chores or prolonged standing",
      "Exception/Exclusion": "None stated",
      "Document required": "Clinical documentation describing daily pain severity and specific functional limitations.",
      "Source text": "CMM-609.5 requires 'significant level of pain on a daily basis defined as clinically significant functional impairment.'"
    },
    {
      "Criterion ID": "CMM609.5-3",
      "Criterion": "There must be less than clinically meaningful improvement with prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or with a provider-directed exercise program.",
      "Condition/Indication": "Degenerative spondylolisthesis without spondylolysis; spondylolisthesis with spondylolysis; adult symptomatic degenerative spinal deformity",
      "Logic": "OR between the two treatment options; AND with the other criteria in the applicable condition category",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment may be excluded when contraindicated.",
      "Document required": "Treatment history, medication records, and/or documentation of a provider-directed exercise program and response over at least 3 consecutive months; document any contraindication.",
      "Source text": "CMM-609.5 requires less than clinically meaningful improvement with either medication treatment or a provider-directed exercise program 'for at least three (3) consecutive months,' unless contraindicated."
    },
    {
      "Criterion ID": "CMM609.5-4",
      "Criterion": "There must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "All CMM-609.5 condition categories",
      "Logic": "AND",
      "Threshold": "None",
      "Exception/Exclusion": "Unmanaged significant disorders are exclusions; examples include major depressive disorder, chronic pain syndrome, secondary gain, and opioid or alcohol use disorders.",
      "Document required": "Documentation of mental and behavioral health assessment and management status.",
      "Source text": "CMM-609.5 requires 'Absence of unmanaged significant mental and/or behavioral health disorders.'"
    },
    {
      "Criterion ID": "CMM609.5-5",
      "Criterion": "Nicotine-free status must be documented either by being a never-smoker or by abstinence from smoking, smokeless tobacco, and/or nicotine replacement therapy validated by objective cotinine testing.",
      "Condition/Indication": "All CMM-609.5 condition categories",
      "Logic": "OR between never-smoker status and documented abstinence with testing; AND with other applicable criteria",
      "Threshold": "Abstinence for at least 6 weeks before planned surgery; cotinine result within the normal range for the testing method and laboratory",
      "Exception/Exclusion": "None stated",
      "Document required": "Documentation that the individual is a never-smoker, or objective serum, urinary, or saliva cotinine testing verifying a normal result after at least 6 weeks of abstinence.",
      "Source text": "CMM-609.5 requires nicotine-free documentation by either never-smoker status or abstinence for 'at least six (6) weeks prior to planned surgery' validated by objective cotinine testing."
    },
    {
      "Criterion ID": "CMM609.5-6",
      "Criterion": "For spondylolisthesis with spondylolysis, imaging at the requested level(s) must show at least one qualifying finding.",
      "Condition/Indication": "Spondylolisthesis with spondylolysis, including isthmic spondylolisthesis",
      "Logic": "OR among the listed imaging findings; AND with all other criteria in this condition category",
      "Threshold": "Meyerding Grade I or II with radiographic progression; Meyerding Grade III or higher with at least 50% anterior slippage or radiographic progression; or multi-level spondylolysis",
      "Exception/Exclusion": "Progressive spinal pain without confirmatory imaging showing progression is also listed as a qualifying finding.",
      "Document required": "Plain radiographs and relevant imaging documenting the spondylolisthesis grade, anterior slippage, progression when applicable, progressive spinal pain, or multi-level spondylolysis.",
      "Source text": "CMM-609.5 lists qualifying imaging findings including Meyerding Grade I-II with progression, Grade III or higher with '≥50% anterior slippage' or progression, progressive spinal pain without confirmatory progression imaging, or multi-level spondylolysis."
    },
    {
      "Criterion ID": "CMM609.5-7",
      "Criterion": "For discogenic lower back pain/degenerative disc disease, imaging must show moderate to severe single-level disc degeneration at the requested level(s).",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND with all other criteria in this condition category",
      "Threshold": "Moderate to severe; single level",
      "Exception/Exclusion": "None stated",
      "Document required": "Plain x-rays and advanced imaging, such as CT or MRI, documenting moderate to severe single-level degeneration.",
      "Source text": "CMM-609.5 requires plain x-rays and advanced imaging showing 'moderate to severe single-level disc degeneration.'"
    },
    {
      "Criterion ID": "CMM609.5-8",
      "Criterion": "For discogenic lower back pain/degenerative disc disease, there must be chronic, unremitting discogenic axial lower back pain and associated disability secondary to single-level DDD.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND with all other criteria in this condition category",
      "Threshold": "At least 1 year",
      "Exception/Exclusion": "None stated",
      "Document required": "Clinical documentation describing chronic unremitting discogenic axial low back pain, associated disability, and duration of at least 1 year.",
      "Source text": "CMM-609.5 requires pain and disability secondary to single-level DDD 'for at least one year.'"
    },
    {
      "Criterion ID": "CMM609.5-9",
      "Criterion": "For discogenic lower back pain/degenerative disc disease, structured physician-supervised, multimodal, nonoperative care with licensed healthcare professionals must include regularly scheduled appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two qualifying treatments.",
      "Condition/Indication": "Discogenic lower back pain/degenerative disc disease",
      "Logic": "AND for regularly scheduled appointments and follow-up evaluation; AND with less than meaningful improvement from at least 2 treatments; OR among the qualifying treatment options",
      "Threshold": "At least 2 treatment modalities; medication and provider-directed exercise options require at least 12 consecutive months",
      "Exception/Exclusion": "Qualifying treatments may be excluded when contraindicated.",
      "Document required": "Records of regularly scheduled visits, follow-up evaluations, and treatment response for at least two of the following: prescription-strength medications for at least 12 consecutive months; provider-directed exercise for at least 12 consecutive months; epidural steroid injections or selective nerve root blocks at the requested surgical level(s); or facet injections, medial branch blocks, or radiofrequency ablation. Document contraindications when applicable.",
      "Source text": "CMM-609.5 requires structured physician-supervised multimodal care with 'regularly scheduled appointments,' 'follow-up evaluation,' and less than meaningful improvement with 'at least TWO' listed treatments."
    },
    {
      "Criterion ID": "CMM609.5-10",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show either a qualifying coronal plane deformity or a qualifying sagittal imbalance.",
      "Condition/Indication": "Adult symptomatic degenerative spinal deformity",
      "Logic": "OR between coronal plane deformity and sagittal imbalance; OR among findings within each category; AND with all other criteria in this condition category",
      "Threshold": "Cobb angle >30 degrees; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15 degrees",
      "Exception/Exclusion": "None stated",
      "Document required": "Imaging measurements and reports documenting the qualifying coronal deformity or sagittal imbalance, including asymmetric disc collapse with symptomatic foraminal narrowing or global coronal imbalance when applicable.",
      "Source text": "CMM-609.5 requires either coronal plane deformity, including 'Cobb angle >30°,' asymmetric disc collapse, or global coronal imbalance, OR sagittal imbalance, including 'sagittal vertebral axis measurement >8cm' or 'pelvic incidence-lumbar lordosis >15°.'"
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "Adjacent segment disease requires both a prior adjacent-level lumbar fusion performed at least 6 months earlier and fulfillment of the applicable procedure-specific criteria.",
    "CMM-609.5 is applicable to lumbar fusion without decompression. CMM-609.4 may apply if decompression is included.",
    "For several condition categories, the guideline requires all associated criteria, while specified imaging and treatment alternatives use OR logic.",
    "Medication and exercise treatment requirements may be waived when contraindicated, but the contraindication must be documented.",
    "Nicotine-free status requires either documented never-smoker status or at least 6 weeks of abstinence validated by objective cotinine testing."
  ]
}

Query: Vertebral Corpectomy (Vertebral Body Resection), Partial Or Complete, Anterior Approach With Decompression Of Spinal Cord And/Or Nerve Root(S); Cervical, Single Segment Radiculopathy

S10
S8
S12
S14
S16

{
  "Query": {
    "Condition": "Radiculopathy",
    "CPT": "63081",
    "Procedure_name": "Vertebral Corpectomy (Vertebral Body Resection), Partial Or Complete, Anterior Approach With Decompression Of Spinal Cord And/Or Nerve Root(S); Cervical, Single Segment"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "ACDF",
  "Referred Sections": [
    "CMM-601.5: Anterior Cervical Corpectomy",
    "CMM-601.4: Initial Primary Anterior Cervical Discectomy and Fusion (ACDF)",
    "CMM-601.6: Repeat Anterior Cervical Discectomy and Fusion (ACDF) at the Same Level",
    "CMM-601.7: Adjacent Segment Disease",
    "CMM-601.8: ACDF Following Failed Cervical Disc Arthroplasty Surgery"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "Anterior cervical corpectomy with fusion is medically necessary only when all corpectomy criteria and the applicable ACDF criteria are met.",
      "Condition/Indication": "Anterior cervical corpectomy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Operative plan and clinical documentation supporting the corpectomy indication and fulfillment of the applicable ACDF criteria.",
      "Source text": "“Anterior cervical corpectomy with fusion is considered medically necessary ... when ALL of the following criteria have been met.”"
    },
    {
      "Criterion ID": "2",
      "Criterion": "Complete corpectomy or partial corpectomy involving removal of at least one-half of the vertebral body must be performed for infection, trauma, tumor, or compression at or behind the level of the vertebral body.",
      "Condition/Indication": "Anterior cervical corpectomy",
      "Logic": "AND, with any one of the listed indications",
      "Threshold": "Partial corpectomy requires removal of at least one-half of the vertebral body",
      "Exception/Exclusion": "Corpectomy is not considered qualifying when performed for resection of osteophytes alone.",
      "Document required": "Imaging, diagnosis, and operative documentation identifying infection, trauma, tumor, or vertebral-body-level/retrovertebral compression, and documenting the extent of vertebral body removal.",
      "Source text": "“Complete corpectomy or partial corpectomy (i.e., removal of at least one-half of the vertebral body [not for resection of osteophytes alone]) is performed for ANY of the following: infection, trauma, tumor, compression at or behind the level of the vertebral body.”"
    },
    {
      "Criterion ID": "3",
      "Criterion": "The corpectomy must be performed with cervical fusion.",
      "Condition/Indication": "Anterior cervical corpectomy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Surgical plan documenting cervical fusion accompanying the corpectomy.",
      "Source text": "“Anterior cervical corpectomy must be performed with a cervical fusion due to the iatrogenic instability of the corpectomy procedure.”"
    },
    {
      "Criterion ID": "4",
      "Criterion": "Radiculopathy symptoms must include both clinically significant daily pain causing functional impairment and unremitting radicular pain to the shoulder girdle and/or upper extremity resulting in disability.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical history documenting daily pain, functional impairment, distribution and persistence of radicular pain, and resulting disability.",
      "Source text": "CMM-601.4: “Symptoms include BOTH of the following: significant level of pain on a daily basis defined as clinically significant functional impairment ...; unremitting radicular pain to shoulder girdle and/or upper extremity resulting in disability.”"
    },
    {
      "Criterion ID": "5",
      "Criterion": "Physical examination must show at least one qualifying finding: dermatomal sensory deficit, motor deficit, reflex changes, shoulder abduction relief sign, nerve root tension sign, or unremitting radicular pain without concordant objective physical examination findings.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "OR among examination findings",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Detailed cervical and neurologic examination documenting at least one listed finding.",
      "Source text": "CMM-601.4: “Physical exam findings include ANY of the following...”"
    },
    {
      "Criterion ID": "6",
      "Criterion": "There must be less than clinically meaningful improvement with at least two conservative treatments, unless contraindicated: prescription-strength analgesics, steroids, gabapentinoids and/or NSAIDs for six weeks; provider-directed exercise for six weeks; or epidural steroid injection(s)/selective nerve root block(s) at the requested surgical level(s).",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "At least 2 of 3; AND inadequate improvement",
      "Threshold": "Medication therapy and provider-directed exercise: 6 weeks",
      "Exception/Exclusion": "Conservative treatment may be omitted when contraindicated.",
      "Document required": "Treatment history, duration, response, and any contraindication for each conservative modality; injection or block documentation must identify the same level(s) as the requested surgery.",
      "Source text": "CMM-601.4: “Less than clinically meaningful improvement with at least TWO of the following (unless contraindicated)... for six (6) weeks.”"
    },
    {
      "Criterion ID": "7",
      "Criterion": "Plain cervical spine x-rays, including flexion/extension lateral views, must have been performed.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Cervical spine x-ray reports, including flexion/extension lateral views.",
      "Source text": "CMM-601.4: “Plain x-rays of the cervical spine (including flexion/extension lateral views) have been performed.”"
    },
    {
      "Criterion ID": "8",
      "Criterion": "MRI or CT must show concordant neural structure compression at the requested level(s) caused by a herniated disc, synovial or arachnoid cyst, central/lateral/foraminal stenosis, or osteophytes.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "AND, with any one listed cause",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "MRI/CT report identifying the requested level(s), neural compression, the cause of compression, and concordance with symptoms and physical examination findings.",
      "Source text": "CMM-601.4: “MRI/CT shows neural structure compression at the requested level(s) that is concordant ... and that is caused by ANY of the following...”"
    },
    {
      "Criterion ID": "9",
      "Criterion": "There must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Examples include major depressive disorder, chronic pain syndrome, secondary gain, and opioid or alcohol use disorders.",
      "Document required": "Documentation addressing relevant mental and behavioral health conditions and their management status.",
      "Source text": "CMM-601.4: “Absence of unmanaged significant mental and/or behavioral health disorders...”"
    },
    {
      "Criterion ID": "10",
      "Criterion": "Nicotine-free status must be documented as either never-smoker status or abstinence from smoking, smokeless tobacco, and/or nicotine replacement therapy for at least six weeks before surgery with objective cotinine testing within the normal range.",
      "Condition/Indication": "Initial primary ACDF for radiculopathy",
      "Logic": "OR",
      "Threshold": "At least 6 weeks nicotine-free before planned surgery",
      "Exception/Exclusion": null,
      "Document required": "Smoking/nicotine history and, when applicable, serum, urinary, or saliva cotinine test results verified as within the normal range for the testing method and laboratory.",
      "Source text": "CMM-601.4: “Documentation of nicotine-free status with EITHER of the following...”"
    },
    {
      "Criterion ID": "11",
      "Criterion": "For repeat ACDF at the same level for radiculopathy with pseudoarthrosis, more than six months must have elapsed since the prior ACDF at that level.",
      "Condition/Indication": "Repeat ACDF at the same level—radiculopathy with pseudoarthrosis",
      "Logic": "AND",
      "Threshold": ">6 months since prior ACDF at the same level",
      "Exception/Exclusion": null,
      "Document required": "Prior operative report and documentation of the date and level of the prior ACDF.",
      "Source text": "CMM-601.6: “Greater than six (6) months since the prior anterior cervical discectomy and fusion (ACDF) at the same level.”"
    },
    {
      "Criterion ID": "12",
      "Criterion": "Repeat ACDF for radiculopathy with pseudoarthrosis must meet the same radiculopathy symptom, examination, conservative-treatment, mental-health, and nicotine-free criteria described for initial ACDF.",
      "Condition/Indication": "Repeat ACDF at the same level—radiculopathy with pseudoarthrosis",
      "Logic": "AND; symptom elements are AND, examination findings are OR, conservative treatments require at least 2 of 3",
      "Threshold": "Medication therapy and provider-directed exercise: 6 weeks; nicotine-free: at least 6 weeks; prior ACDF: >6 months",
      "Exception/Exclusion": "Conservative treatment may be omitted when contraindicated; nicotine-free status may be established by never-smoker status.",
      "Document required": "Symptoms, neurologic examination, conservative-treatment history and response, mental/behavioral health status, nicotine history and testing when applicable.",
      "Source text": "CMM-601.6: “Radiculopathy with Pseudoarthrosis” criteria."
    },
    {
      "Criterion ID": "13",
      "Criterion": "Post-operative imaging performed no less than six months after the prior cervical fusion must show pseudoarthrosis at the requested level(s).",
      "Condition/Indication": "Repeat ACDF at the same level—radiculopathy with pseudoarthrosis",
      "Logic": "AND",
      "Threshold": "Imaging performed >=6 months after prior cervical fusion",
      "Exception/Exclusion": null,
      "Document required": "Post-operative imaging report documenting pseudoarthrosis at the requested level(s) and the imaging date.",
      "Source text": "CMM-601.6: “Post-operative imaging (performed at no less than six (6) months after the prior cervical fusion) shows pseudoarthrosis...”"
    },
    {
      "Criterion ID": "14",
      "Criterion": "Post-operative MRI/CT must show concordant neural structure compression at the requested level(s) caused by a herniated disc, synovial or arachnoid cyst, central/lateral/foraminal stenosis, or osteophytes.",
      "Condition/Indication": "Repeat ACDF at the same level—radiculopathy with pseudoarthrosis",
      "Logic": "AND, with any one listed cause",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Post-operative MRI/CT report showing the level, neural compression, cause, and concordance with symptoms and physical examination findings.",
      "Source text": "CMM-601.6: “Post-operative MRI/CT shows neural structure compression ... caused by ANY of the following...”"
    },
    {
      "Criterion ID": "15",
      "Criterion": "For adjacent segment disease with radiculopathy, more than six months must have elapsed since the prior cervical decompression or fusion at the adjacent level.",
      "Condition/Indication": "Adjacent segment disease—radiculopathy",
      "Logic": "AND",
      "Threshold": ">6 months since prior cervical decompression or fusion at an adjacent level",
      "Exception/Exclusion": null,
      "Document required": "Prior operative records documenting the procedure, level, and date.",
      "Source text": "CMM-601.7: “Greater than six (6) months since the prior cervical decompression or cervical fusion at an adjacent level.”"
    },
    {
      "Criterion ID": "16",
      "Criterion": "Adjacent segment disease with radiculopathy must meet the specified radiculopathy symptoms, examination, conservative-treatment, imaging, mental-health, and nicotine-free criteria.",
      "Condition/Indication": "Adjacent segment disease—radiculopathy",
      "Logic": "AND; examination findings are OR; conservative treatment requires at least 2 of 3",
      "Threshold": "Medication therapy and provider-directed exercise: 6 weeks; prior procedure: >6 months; nicotine-free: at least 6 weeks",
      "Exception/Exclusion": "Conservative treatment may be omitted when contraindicated; nicotine-free status may be established by never-smoker status.",
      "Document required": "Symptoms and functional impairment, neurologic examination, conservative-treatment history and response, mental/behavioral health status, nicotine documentation, and imaging documentation.",
      "Source text": "CMM-601.7: “Radiculopathy” criteria for adjacent segment disease."
    },
    {
      "Criterion ID": "17",
      "Criterion": "Plain cervical x-rays, including flexion/extension lateral views, and advanced diagnostic imaging must show successful decompression and fusion at the previous operative level.",
      "Condition/Indication": "Adjacent segment disease—radiculopathy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "X-ray reports, including flexion/extension views, and advanced imaging reports documenting successful prior-level decompression and fusion.",
      "Source text": "CMM-601.7: “Plain x-rays ... and advanced diagnostic imaging show successful decompression and fusion at the previous operative level.”"
    },
    {
      "Criterion ID": "18",
      "Criterion": "MRI/CT must show concordant neural structure compression at the requested adjacent level(s) caused by a herniated disc, synovial or arachnoid cyst, central/lateral/foraminal stenosis, or osteophytes.",
      "Condition/Indication": "Adjacent segment disease—radiculopathy",
      "Logic": "AND, with any one listed cause",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "MRI/CT report documenting the requested level(s), neural compression, cause, and concordance with symptoms and examination findings.",
      "Source text": "CMM-601.7: “MRI/CT shows neural structure compression ... caused by ANY of the following...”"
    },
    {
      "Criterion ID": "19",
      "Criterion": "For ACDF following failed cervical disc arthroplasty with radiculopathy, more than six months must have elapsed since the prior cervical total disc arthroplasty at the same level.",
      "Condition/Indication": "Failed cervical disc arthroplasty—radiculopathy",
      "Logic": "AND",
      "Threshold": ">6 months since prior cervical total disc arthroplasty at the same level",
      "Exception/Exclusion": null,
      "Document required": "Prior arthroplasty operative report documenting the level and date.",
      "Source text": "CMM-601.8: “Greater than six (6) months since the prior cervical total disc arthroplasty at the same level.”"
    },
    {
      "Criterion ID": "20",
      "Criterion": "ACDF following failed cervical disc arthroplasty with radiculopathy must meet the specified radiculopathy symptoms, examination, conservative-treatment, MRI/CT, mental-health, and nicotine-free criteria.",
      "Condition/Indication": "Failed cervical disc arthroplasty—radiculopathy",
      "Logic": "AND; examination findings are OR; conservative treatment requires at least 2 of 3",
      "Threshold": "Medication therapy and provider-directed exercise: 6 weeks; prior arthroplasty: >6 months; nicotine-free: at least 6 weeks",
      "Exception/Exclusion": "Conservative treatment may be omitted when contraindicated; nicotine-free status may be established by never-smoker status.",
      "Document required": "Symptoms and disability, neurologic examination, conservative-treatment history and response, post-operative MRI/CT report, mental/behavioral health documentation, and nicotine history/testing when applicable.",
      "Source text": "CMM-601.8: “Radiculopathy” criteria following failed cervical disc arthroplasty."
    },
    {
      "Criterion ID": "21",
      "Criterion": "Post-operative MRI/CT must show concordant neural structure compression at the requested level(s) caused by a herniated disc, synovial or arachnoid cyst, central/lateral/foraminal stenosis, or osteophytes.",
      "Condition/Indication": "Failed cervical disc arthroplasty—radiculopathy",
      "Logic": "AND, with any one listed cause",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Post-operative MRI/CT report identifying the requested level(s), neural compression, cause, and concordance with symptoms and physical examination findings.",
      "Source text": "CMM-601.8: “Post-operative MRI/CT shows neural structure compression ... caused by ANY of the following...”"
    },
    {
      "Criterion ID": "22",
      "Criterion": "A failed cervical disc arthroplasty implant may independently qualify when post-operative imaging shows implant malposition or failure.",
      "Condition/Indication": "Failed cervical disc arthroplasty implant",
      "Logic": "OR with the other failed-arthroplasty conditions",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Post-operative imaging report documenting implant malposition or failure, such as subsidence, loosening, infection, dislocation, subluxation, vertebral body fracture, or dislodgement.",
      "Source text": "CMM-601.8: “Failed Cervical Disc Arthroplasty Implant—Post-operative imaging shows evidence of cervical disc arthroplasty implant malposition or failure...”"
    }
  ],
  "Non-Indications": [
    "Partial corpectomy performed only for resection of osteophytes without removal of at least one-half of the vertebral body.",
    "Anterior cervical corpectomy performed without accompanying cervical fusion."
  ],
  "Important criteria & exceptions": [
    "The corpectomy-specific indication requires infection, trauma, tumor, or compression at/behind the vertebral body; these indications are separate from the ACDF radiculopathy criteria.",
    "The applicable ACDF pathway depends on whether the procedure is initial primary ACDF, repeat ACDF at the same level, treatment of adjacent segment disease, or conversion after failed cervical disc arthroplasty.",
    "Where conservative treatment is required, at least two listed modalities must provide less than clinically meaningful improvement unless contraindicated.",
    "Nicotine-free status may be documented by never-smoker status or by at least six weeks of abstinence validated with objective cotinine testing within the laboratory's normal range.",
    "For repeat ACDF, pseudoarthrosis imaging must be performed no less than six months after the prior cervical fusion.",
    "For repeat ACDF and adjacent segment disease, the prior procedure must generally have occurred more than six months before the requested surgery."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S4
S12
S8
S10

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.6: Adjacent Segment Disease",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to spinal fusion for a fixed sagittal plane deformity requiring greater than 30 degrees of correction.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "One of the two deformity indications must be met.",
      "Threshold": ">30 degrees of correction",
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation describing the fixed sagittal plane deformity and the planned degree of correction; operative plan documenting lumbar three-column osteotomy with fusion.",
      "Source text": "CMM-609.2: Lumbar three-column osteotomy is medically necessary in addition to fusion when performed for a fixed sagittal plane deformity requiring >30° of correction (PSO)."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to spinal fusion for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "Alternative to Criterion 1; one of the two deformity indications must be met.",
      "Threshold": "Coronal deformity >60 degrees",
      "Exception/Exclusion": null,
      "Document required": "Imaging and clinical documentation showing a large, fixed coronal deformity greater than 60 degrees and documentation that it is amenable to asymmetric osteotomy; operative plan documenting lumbar three-column osteotomy with fusion.",
      "Source text": "CMM-609.2: Lumbar three-column osteotomy is medically necessary in addition to fusion for large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy."
    },
    {
      "Criterion ID": "3",
      "Criterion": "The prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "Required AND criterion with the applicable lumbar fusion criteria.",
      "Threshold": "At least 6 months prior",
      "Exception/Exclusion": null,
      "Document required": "Operative records or other medical records documenting the date and level of the prior adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: Lumbar fusion for adjacent segment disease requires that the prior adjacent-level lumbar fusion was performed at least 6 months prior."
    },
    {
      "Criterion ID": "4",
      "Criterion": "The individual must meet the applicable criteria for lumbar fusion with decompression or lumbar fusion without decompression.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "Required AND with Criterion 3; the individual must meet ALL associated criteria under either CMM-609.4 or CMM-609.5, as applicable.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation supporting the applicable CMM-609.4 or CMM-609.5 indication and every associated criterion listed below.",
      "Source text": "CMM-609.6: Criteria must be met in the applicable procedure-specific section, CMM-609.4 or CMM-609.5."
    },
    {
      "Criterion ID": "5",
      "Criterion": "The individual must be a candidate for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Actual Instability, Anticipated Iatrogenic Instability, Adult Symptomatic Degenerative Spinal Deformity, or Initial Disc Herniation",
      "Logic": "Required for the applicable CMM-609.4 categories identified.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical evaluation and supporting records establishing candidacy for lumbar decompression or lumbar corpectomy under CMM-608.",
      "Source text": "CMM-609.4 requires that the individual be a candidate for lumbar decompression or lumbar corpectomy per CMM-608 for Actual Instability, Anticipated Iatrogenic Instability, Adult Symptomatic Degenerative Spinal Deformity, and Initial Disc Herniation."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For actual instability, imaging must show at least one qualifying instability finding: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis with qualifying progression, grade, pain, or multilevel spondylolysis; postoperative instability from facet excision; pars fracture; or iatrogenic spondylolisthesis after prior decompression.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Actual Instability",
      "Logic": "At least one imaging or clinical finding is required; the findings within each listed alternative are as specified.",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher; Meyerding Grade III or higher with >=50% anterior slippage; facet excision >50% bilaterally or >=75% of one facet",
      "Exception/Exclusion": "If instability is created or identified intra-operatively, the listed imaging criteria are not required.",
      "Document required": "Flexion-extension or supine/upright radiographs, advanced imaging when applicable, documentation of spondylolisthesis grade and slippage, facet excision, pars fracture, or prior decompression-related iatrogenic instability.",
      "Source text": "CMM-609.4 Actual Instability imaging findings include degenerative or isthmic spondylolisthesis, postoperative instability from facet excision, pars fracture, and iatrogenic spondylolisthesis."
    },
    {
      "Criterion ID": "7",
      "Criterion": "For anticipated iatrogenic instability, the planned decompression must be expected to create instability through qualifying facet excision, pars removal, decompression for spondylolisthesis with foraminal stenosis, or partial/complete corpectomy.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Anticipated Iatrogenic Instability",
      "Logic": "At least one listed cause of anticipated iatrogenic instability is required.",
      "Threshold": "Facet excision >50% bilaterally or >=75% of a single facet; corpectomy removing at least one-third of the vertebral body; Meyerding Grade I or higher for decompression-related spondylolisthesis",
      "Exception/Exclusion": "Corpectomy for resection of osteophytes alone does not qualify.",
      "Document required": "Operative plan and imaging documenting the anticipated facet or pars removal, spondylolisthesis with foraminal stenosis, or planned corpectomy and the extent of vertebral-body removal.",
      "Source text": "CMM-609.4: Anticipated iatrogenic instability may result from facet excision, pars interarticularis removal, decompression for Meyerding Grade I or higher spondylolisthesis with foraminal stenosis, or corpectomy removing at least one-third of the vertebral body."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For adult symptomatic degenerative spinal deformity, imaging must show either a qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "One qualifying coronal or sagittal finding is required.",
      "Threshold": "Cobb angle >30 degrees; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15 degrees",
      "Exception/Exclusion": null,
      "Document required": "Standing spinal radiographs and/or other imaging documenting the Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis, or pelvic incidence-lumbar lordosis measurement.",
      "Source text": "CMM-609.4: Imaging must show coronal deformity including Cobb angle >30°, asymmetric disc collapse with symptomatic foraminal narrowing, or global coronal imbalance, OR sagittal imbalance including SVA >8 cm or PI-LL >15°."
    },
    {
      "Criterion ID": "9",
      "Criterion": "For initial disc herniation, advanced imaging must show a qualifying primary lumbar disc herniation for which fusion is required because of the anatomic location or necessary facet resection.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Initial Disc Herniation",
      "Logic": "At least one listed imaging finding is required.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Advanced imaging documenting primary extraforaminal L5-S1 herniation with iliac-wing limitation, primary foraminal herniation requiring facet resection and causing iatrogenic instability, or primary lumbar herniation at the spinal-cord level due to low-lying conus medullaris; documentation of candidacy for initial primary lumbar discectomy.",
      "Source text": "CMM-609.4: Advanced imaging must show one of the listed primary disc herniation conditions, and the individual must be a candidate for initial primary lumbar discectomy."
    },
    {
      "Criterion ID": "10",
      "Criterion": "For recurrent disc herniation, imaging must show anterolisthesis at the requested level resulting in dynamic instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Recurrent Disc Herniation",
      "Logic": "One of the two imaging findings is required, along with candidacy for repeat lumbar discectomy.",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher",
      "Exception/Exclusion": null,
      "Document required": "Imaging documenting anterolisthesis and either dynamic instability on flexion-extension or supine/upright comparison, or Meyerding Grade II or higher spondylolisthesis; documentation of candidacy for repeat lumbar discectomy under CMM 606.3.",
      "Source text": "CMM-609.4: Recurrent disc herniation requires candidacy for repeat lumbar discectomy and imaging evidence of anterolisthesis with dynamic instability or Meyerding Grade II or higher spondylolisthesis."
    },
    {
      "Criterion ID": "11",
      "Criterion": "For second or greater recurrent disc herniation, the individual must be a candidate for repeat lumbar discectomy.",
      "Condition/Indication": "Lumbar Fusion with Decompression - Second or Greater Recurrent Disc Herniation",
      "Logic": "Required for this indication.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation establishing second or greater recurrent disc herniation and candidacy for repeat lumbar discectomy under CMM 606.3.",
      "Source text": "CMM-609.4: Second or greater recurrent disc herniation requires candidacy for repeat lumbar discectomy per CMM 606.3."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For lumbar fusion without decompression for degenerative spondylolisthesis without spondylolysis, imaging must show dynamic instability or Meyerding Grade II or higher spondylolisthesis.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Degenerative Spondylolisthesis without Spondylolysis",
      "Logic": "One imaging finding is required.",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher",
      "Exception/Exclusion": null,
      "Document required": "Flexion-extension or supine/upright comparison radiographs documenting translational difference, or imaging documenting Meyerding Grade II or higher spondylolisthesis at the requested level.",
      "Source text": "CMM-609.5: Degenerative spondylolisthesis without spondylolysis requires dynamic segmental instability with a difference >3 mm or Meyerding Grade II or higher spondylolisthesis."
    },
    {
      "Criterion ID": "13",
      "Criterion": "For lumbar fusion without decompression for spondylolisthesis with spondylolysis, imaging must show qualifying spondylolisthesis progression, grade/slippage, progressive spinal pain without confirmatory imaging progression, or multilevel spondylolysis.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Spondylolisthesis with Spondylolysis",
      "Logic": "At least one listed imaging or clinical finding is required.",
      "Threshold": "Meyerding Grade I or II with radiographic progression; Meyerding Grade III or higher with >=50% anterior slippage",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and clinical records documenting the applicable spondylolisthesis grade, anterior slippage, progression, progressive spinal pain, or multilevel spondylolysis.",
      "Source text": "CMM-609.5: Spondylolisthesis with spondylolysis requires at least one of the listed progression, grade/slippage, progressive-pain, or multilevel-spondylolysis findings."
    },
    {
      "Criterion ID": "14",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis or spondylolisthesis with spondylolysis, symptoms must include significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Spondylolisthesis",
      "Logic": "Required AND with the applicable imaging, conservative-treatment, behavioral-health, and nicotine-status criteria.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation of daily pain and functional impairment, such as inability to perform household chores or prolonged standing.",
      "Source text": "CMM-609.5: Symptoms must include significant daily pain defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "15",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis or spondylolisthesis with spondylolysis, there must be less than clinically meaningful improvement with prescription-strength medication therapy or a provider-directed exercise program.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Spondylolisthesis",
      "Logic": "Less than meaningful improvement with either treatment option is required, unless contraindicated.",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment may be omitted when contraindicated.",
      "Document required": "Treatment history documenting at least 3 consecutive months of prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or a provider-directed exercise program, with inadequate clinical improvement and any contraindication.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either medication therapy or provider-directed exercise for at least 3 consecutive months."
    },
    {
      "Criterion ID": "16",
      "Criterion": "For discogenic lower back pain/degenerative disc disease, imaging must show moderate to severe single-level disc degeneration at the requested level.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Discogenic Lower Back Pain/DDD",
      "Logic": "Required AND with the remaining DDD criteria.",
      "Threshold": "Moderate to severe; single level",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and advanced imaging, such as CT or MRI, documenting moderate to severe single-level disc degeneration at the requested level.",
      "Source text": "CMM-609.5: Plain x-rays and advanced imaging must show moderate to severe single-level disc degeneration."
    },
    {
      "Criterion ID": "17",
      "Criterion": "For discogenic lower back pain/degenerative disc disease, the individual must have chronic, unremitting discogenic axial low-back pain and associated disability secondary to single-level lumbar DDD.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Discogenic Lower Back Pain/DDD",
      "Logic": "Required AND with the remaining DDD criteria.",
      "Threshold": "At least 1 year",
      "Exception/Exclusion": null,
      "Document required": "Clinical records documenting chronic, unremitting discogenic axial low-back pain and associated disability for at least 1 year.",
      "Source text": "CMM-609.5: Chronic, unremitting discogenic axial lower back pain and associated disability must be present for at least one year."
    },
    {
      "Criterion ID": "18",
      "Criterion": "For discogenic lower back pain/DDD, symptoms must include significant daily pain causing clinically significant functional impairment.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Discogenic Lower Back Pain/DDD",
      "Logic": "Required AND with the remaining DDD criteria.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Clinical documentation of daily pain and functional impairment, such as inability to perform household chores or prolonged standing.",
      "Source text": "CMM-609.5: Symptoms must include significant daily pain defined as clinically significant functional impairment."
    },
    {
      "Criterion ID": "19",
      "Criterion": "For discogenic lower back pain/DDD, structured physician-supervised multimodal nonoperative care must include regularly scheduled appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two specified treatments.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Discogenic Lower Back Pain/DDD",
      "Logic": "All components of the structured program are required; inadequate improvement with at least two treatments is required unless contraindicated.",
      "Threshold": "Medication and provider-directed exercise: at least 12 consecutive months",
      "Exception/Exclusion": "Treatment may be omitted when contraindicated.",
      "Document required": "Records of regularly scheduled appointments and follow-up evaluations, plus treatment documentation for at least two of: prescription-strength medications for at least 12 consecutive months; provider-directed exercise for at least 12 consecutive months; epidural steroid injection(s) or selective nerve-root block(s) at the surgical level(s); facet injections, medial branch blocks, or radiofrequency ablation(s), with less than clinically meaningful improvement.",
      "Source text": "CMM-609.5: Structured physician-supervised multimodal nonoperative care requires scheduled appointments, follow-up evaluation, and inadequate improvement with at least two listed treatments."
    },
    {
      "Criterion ID": "20",
      "Criterion": "For adult symptomatic degenerative spinal deformity without decompression, imaging must show a qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "One qualifying coronal or sagittal finding is required.",
      "Threshold": "Cobb angle >30 degrees; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15 degrees",
      "Exception/Exclusion": null,
      "Document required": "Imaging documenting Cobb angle, asymmetric disc collapse with symptomatic foraminal narrowing, global coronal imbalance, sagittal vertebral axis, or pelvic incidence-lumbar lordosis.",
      "Source text": "CMM-609.5: Adult symptomatic degenerative spinal deformity requires qualifying coronal deformity or sagittal imbalance."
    },
    {
      "Criterion ID": "21",
      "Criterion": "For adult symptomatic degenerative spinal deformity without decompression, there must be less than clinically meaningful improvement with medication therapy or a provider-directed exercise program.",
      "Condition/Indication": "Lumbar Fusion without Decompression - Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "Less than meaningful improvement with either treatment option is required, unless contraindicated.",
      "Threshold": "At least 3 consecutive months",
      "Exception/Exclusion": "Treatment may be omitted when contraindicated.",
      "Document required": "Treatment records documenting at least 3 consecutive months of prescription-strength analgesics, steroids, gabapentinoids, and/or NSAIDs, or provider-directed exercise, with inadequate improvement and any contraindication.",
      "Source text": "CMM-609.5: Less than clinically meaningful improvement with either medication therapy or provider-directed exercise for at least 3 consecutive months."
    },
    {
      "Criterion ID": "22",
      "Criterion": "There must be no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "Lumbar Fusion with or without Decompression",
      "Logic": "Required for the applicable fusion indication when specified by the procedure-specific section.",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Behavioral-health assessment and medical records documenting absence or management of major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, alcohol use disorder, or other significant unmanaged mental/behavioral health conditions.",
      "Source text": "CMM-609.4 and CMM-609.5 require absence of unmanaged significant mental and/or behavioral health disorders for the applicable lumbar fusion indications."
    },
    {
      "Criterion ID": "23",
      "Criterion": "Nicotine-free status must be documented.",
      "Condition/Indication": "Lumbar Fusion with or without Decompression",
      "Logic": "Either the individual is a never-smoker OR has abstained from specified nicotine products for the required period with objective testing.",
      "Threshold": "At least 6 weeks before planned surgery; cotinine testing within the laboratory's normal range",
      "Exception/Exclusion": null,
      "Document required": "Documentation that the individual is a never-smoker, or documentation of abstinence from smoking, smokeless tobacco, and/or nicotine replacement therapy for at least 6 weeks before surgery, validated by serum, urinary, or saliva cotinine testing within the testing method and laboratory's normal range.",
      "Source text": "CMM-609.4 and CMM-609.5: Documentation of nicotine-free status requires either never-smoker status or at least 6 weeks of abstinence validated by objective cotinine testing."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy must be performed in addition to spinal fusion.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have occurred at least 6 months before the requested procedure.",
    "The applicable lumbar fusion criteria are those under CMM-609.4 when decompression is performed and CMM-609.5 when decompression is not performed.",
    "When instability is created or identified intra-operatively, the imaging criteria for actual instability are not required.",
    "Treatment requirements may be omitted when the specified treatment is contraindicated.",
    "For corpectomy-related anticipated iatrogenic instability, removal of osteophytes alone does not qualify as corpectomy.",
    "CMM-609.2 also references CMM-609.3, CMM-609.7, and CMM-609.8 as possible applicable procedure-specific sections; criteria for those sections were not supplied in the context."
  ]
}

Query: Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar Adjacent segment disease

S4
S8
S10
S12

{
  "Query": {
    "Condition": "Adjacent segment disease",
    "CPT": "22207",
    "Procedure_name": "Osteotomy of spine, posterior or posterolateral approach, 3 columns, 1 vertebral segment (eg. Pedicle/vertebral body subtraction); lumbar"
  },
  "Payer": "Cigna",
  "Prior auth required": "Yes",
  "Policy Name": "Lumbar_Fusion",
  "Referred Sections": [
    "CMM-609.2: Osteotomy",
    "CMM-609.4: Lumbar Fusion (Arthrodesis) with Decompression (Indirect or Direct)",
    "CMM-609.5: Lumbar Fusion (Arthrodesis) without Decompression",
    "CMM-609.6: Adjacent Segment Disease"
  ],
  "Medical Necessity Criteria": [
    {
      "Criterion ID": "1",
      "Criterion": "The lumbar three-column osteotomy must be performed in addition to lumbar fusion.",
      "Condition/Indication": "Three-Column Osteotomy",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Operative plan and clinical documentation identifying the planned three-column osteotomy and associated lumbar fusion.",
      "Source text": "CMM-609.2 states that lumbar three-column osteotomy is medically necessary \"in addition to fusion\" when all criteria are met."
    },
    {
      "Criterion ID": "2",
      "Criterion": "The procedure is performed for a fixed sagittal plane deformity requiring more than 30 degrees of correction.",
      "Condition/Indication": "Three-Column Osteotomy; Pedicle Subtraction Osteotomy (PSO)",
      "Logic": "OR with Criterion 3",
      "Threshold": ">30° of correction",
      "Exception/Exclusion": null,
      "Document required": "Imaging and specialist documentation demonstrating a fixed sagittal plane deformity and the planned degree of correction.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: \"fixed sagittal plane deformity requiring >30° of correction (PSO).\""
    },
    {
      "Criterion ID": "3",
      "Criterion": "The procedure is performed for a large, fixed coronal deformity amenable to asymmetric osteotomy.",
      "Condition/Indication": "Three-Column Osteotomy; Vertebral Column Resection (VCR) or asymmetric osteotomy",
      "Logic": "OR with Criterion 2",
      "Threshold": ">60° coronal deformity",
      "Exception/Exclusion": "The deformity must be fixed and amenable to asymmetric osteotomy.",
      "Document required": "Imaging and specialist documentation demonstrating the size, fixed nature, and operative amenability of the coronal deformity.",
      "Source text": "CMM-609.2: Three-Column Osteotomy: \"large, fixed coronal deformities >60° that are amenable to asymmetric osteotomy.\""
    },
    {
      "Criterion ID": "4",
      "Criterion": "The prior adjacent-level lumbar fusion was performed at least 6 months before the requested surgery.",
      "Condition/Indication": "Adjacent Segment Disease",
      "Logic": "AND",
      "Threshold": "Prior fusion ≥6 months before surgery",
      "Exception/Exclusion": null,
      "Document required": "Prior operative report and/or medical records documenting the date and level of the adjacent-level lumbar fusion.",
      "Source text": "CMM-609.6: \"The prior adjacent-level lumbar fusion was performed at least 6 months prior.\""
    },
    {
      "Criterion ID": "5",
      "Criterion": "The applicable lumbar fusion-with-decompression criteria are met, if decompression is planned.",
      "Condition/Indication": "Adjacent Segment Disease; Lumbar Fusion with Decompression",
      "Logic": "AND with Criterion 4; applicable if decompression is planned",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation establishing one applicable CMM-609.4 indication and all associated criteria, including candidacy for lumbar decompression or corpectomy per CMM-608 when required.",
      "Source text": "CMM-609.6 requires that criteria be met in the applicable procedure-specific section, including CMM-609.4."
    },
    {
      "Criterion ID": "6",
      "Criterion": "For actual instability with decompression, the individual is a candidate for lumbar decompression or lumbar corpectomy per CMM-608.",
      "Condition/Indication": "CMM-609.4; Actual Instability",
      "Logic": "AND with an applicable imaging finding and nicotine-free status",
      "Threshold": null,
      "Exception/Exclusion": "Not applicable when the indication is anticipated iatrogenic instability unless otherwise required by the applicable section.",
      "Document required": "Clinical evaluation and documentation supporting candidacy under CMM-608: Lumbar Decompression.",
      "Source text": "CMM-609.4: Actual Instability requires that the individual be a candidate for lumbar decompression or lumbar corpectomy per CMM-608."
    },
    {
      "Criterion ID": "7",
      "Criterion": "Actual instability is documented by at least one qualifying imaging or structural finding: degenerative spondylolisthesis without spondylolysis with dynamic instability or Meyerding Grade II or higher; spondylolisthesis with spondylolysis with a qualifying progression, severity, pain, or multilevel spondylolysis finding; postoperative instability from facet excision; pars fracture; or iatrogenic spondylolisthesis after prior decompression.",
      "Condition/Indication": "CMM-609.4; Actual Instability",
      "Logic": "OR among the listed findings; AND with the other applicable CMM-609.4 criteria",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher for degenerative spondylolisthesis; Meyerding Grade I or II with radiographic progression; Meyerding Grade III or higher with ≥50% anterior slippage or radiographic progression; facet excision >50% bilaterally or ≥75% of one facet",
      "Exception/Exclusion": "If instability is created and/or identified intraoperatively, the listed imaging criteria are not required.",
      "Document required": "Flexion-extension or supine/upright radiographs, advanced imaging, prior operative reports, and/or operative documentation identifying the qualifying instability.",
      "Source text": "CMM-609.4: Actual Instability imaging findings and criteria exception for instability created or identified intraoperatively."
    },
    {
      "Criterion ID": "8",
      "Criterion": "For anticipated iatrogenic instability with decompression, the individual is a candidate for lumbar decompression or lumbar corpectomy per CMM-608 and the planned procedure is expected to create instability through qualifying posterior element, pars, spondylolisthesis, or corpectomy-related disruption.",
      "Condition/Indication": "CMM-609.4; Anticipated Iatrogenic Instability",
      "Logic": "AND; anticipated instability with ANY one qualifying mechanism",
      "Threshold": "Facet excision >50% bilaterally or ≥75% of a single facet; corpectomy removing at least one-third of the vertebral body",
      "Exception/Exclusion": "Corpectomy criterion does not include resection of osteophytes alone.",
      "Document required": "Decompression/corpectomy plan, imaging, and operative documentation describing the anticipated removal or disruption and need for stabilization.",
      "Source text": "CMM-609.4: Anticipated Iatrogenic Instability."
    },
    {
      "Criterion ID": "9",
      "Criterion": "For adult symptomatic degenerative spinal deformity with decompression, imaging demonstrates either qualifying coronal plane deformity or sagittal imbalance.",
      "Condition/Indication": "CMM-609.4; Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "AND with candidacy, treatment, mental/behavioral health, and nicotine criteria; OR between coronal and sagittal imaging categories",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°",
      "Exception/Exclusion": null,
      "Document required": "Standing radiographs and/or other imaging documenting Cobb angle, coronal imbalance, sagittal vertebral axis, pelvic incidence, and lumbar lordosis as applicable.",
      "Source text": "CMM-609.4: Adult Symptomatic Degenerative Spinal Deformity imaging criteria."
    },
    {
      "Criterion ID": "10",
      "Criterion": "For initial or recurrent disc herniation indications with decompression, the applicable CMM-609.4 criteria must be met.",
      "Condition/Indication": "CMM-609.4; Initial Disc Herniation, Recurrent Disc Herniation, or Second or Greater Recurrent Disc Herniation",
      "Logic": "AND with the applicable indication-specific criteria; only applicable when disc herniation is the documented cause of adjacent segment disease",
      "Threshold": "Dynamic translational alignment difference >3 mm; Meyerding Grade II or higher when recurrent herniation criteria apply",
      "Exception/Exclusion": null,
      "Document required": "Documentation of candidacy for the applicable primary or repeat lumbar discectomy, advanced imaging, and required instability findings.",
      "Source text": "CMM-609.4 includes Initial Disc Herniation, Recurrent Disc Herniation, and Second or Greater Recurrent Disc Herniation indications."
    },
    {
      "Criterion ID": "11",
      "Criterion": "The applicable lumbar fusion-without-decompression criteria are met, if decompression is not planned.",
      "Condition/Indication": "Adjacent Segment Disease; Lumbar Fusion without Decompression",
      "Logic": "AND with Criterion 4; applicable if decompression is not planned",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Documentation establishing one applicable CMM-609.5 indication and all associated criteria.",
      "Source text": "CMM-609.6 requires that criteria be met in the applicable procedure-specific section, including CMM-609.5."
    },
    {
      "Criterion ID": "12",
      "Criterion": "For degenerative spondylolisthesis without spondylolysis, imaging shows dynamic instability or Meyerding Grade II or higher spondylolisthesis, and symptoms cause significant daily pain with clinically significant functional impairment.",
      "Condition/Indication": "CMM-609.5; Degenerative Spondylolisthesis without Spondylolysis",
      "Logic": "AND; OR between the two imaging findings",
      "Threshold": "Translational alignment difference >3 mm; Meyerding Grade II or higher",
      "Exception/Exclusion": null,
      "Document required": "Flexion-extension or supine/upright radiographs, imaging report, and clinical documentation of daily pain and functional impairment.",
      "Source text": "CMM-609.5: Degenerative Spondylolisthesis without Spondylolysis."
    },
    {
      "Criterion ID": "13",
      "Criterion": "For spondylolisthesis with spondylolysis, imaging demonstrates at least one qualifying finding and symptoms cause significant daily pain with clinically significant functional impairment.",
      "Condition/Indication": "CMM-609.5; Spondylolisthesis with Spondylolysis",
      "Logic": "AND; OR among the listed imaging findings",
      "Threshold": "Meyerding Grade I or II with radiographic progression; Meyerding Grade III or higher with ≥50% anterior slippage or radiographic progression",
      "Exception/Exclusion": null,
      "Document required": "Plain radiographs and clinical documentation demonstrating the qualifying spondylolisthesis, progression or pain, and functional impairment.",
      "Source text": "CMM-609.5: Spondylolisthesis with Spondylolysis."
    },
    {
      "Criterion ID": "14",
      "Criterion": "For discogenic lower back pain or degenerative disc disease without decompression, imaging shows moderate to severe single-level disc degeneration, with chronic unremitting discogenic axial pain and associated disability for at least one year.",
      "Condition/Indication": "CMM-609.5; Discogenic Lower Back Pain/Degenerative Disc Disease",
      "Logic": "AND",
      "Threshold": "Pain and disability ≥1 year",
      "Exception/Exclusion": "Single-level disease is required.",
      "Document required": "Plain x-rays and advanced imaging such as CT or MRI, plus clinical documentation of chronic axial pain and associated disability.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": "15",
      "Criterion": "For adult symptomatic degenerative spinal deformity without decompression, imaging demonstrates either qualifying coronal plane deformity or sagittal imbalance, with less than clinically meaningful improvement after conservative treatment.",
      "Condition/Indication": "CMM-609.5; Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "AND; OR between coronal and sagittal imaging categories; OR between the two conservative-treatment options",
      "Threshold": "Cobb angle >30°; sagittal vertebral axis >8 cm; pelvic incidence-lumbar lordosis >15°; conservative treatment for ≥3 consecutive months",
      "Exception/Exclusion": "Conservative-treatment requirement may be met unless contraindicated.",
      "Document required": "Imaging measurements and records documenting at least 3 consecutive months of prescription medication management or a provider-directed exercise program with less than clinically meaningful improvement.",
      "Source text": "CMM-609.5: Adult Symptomatic Degenerative Spinal Deformity."
    },
    {
      "Criterion ID": "16",
      "Criterion": "When required under the applicable CMM-609.5 indication, there is less than clinically meaningful improvement after conservative treatment.",
      "Condition/Indication": "CMM-609.5; Degenerative Spondylolisthesis, Spondylolisthesis with Spondylolysis, or Adult Symptomatic Degenerative Spinal Deformity",
      "Logic": "OR between prescription medication treatment and provider-directed exercise; AND with the applicable indication",
      "Threshold": "≥3 consecutive months",
      "Exception/Exclusion": "Treatment may be considered unless contraindicated.",
      "Document required": "Treatment records identifying medications and/or the provider-directed exercise program, duration, adherence, and response.",
      "Source text": "CMM-609.5 requires less than clinically meaningful improvement with either listed treatment for at least three consecutive months."
    },
    {
      "Criterion ID": "17",
      "Criterion": "For discogenic lower back pain/DDD, structured physician-supervised multimodal nonoperative care includes regular appointments, follow-up evaluation, and less than clinically meaningful improvement with at least two specified treatments.",
      "Condition/Indication": "CMM-609.5; Discogenic Lower Back Pain/Degenerative Disc Disease",
      "Logic": "AND; at least 2 of the listed treatment modalities",
      "Threshold": "Medication and provider-directed exercise modalities for ≥12 consecutive months when used; injections/blocks/RFA at the requested level(s)",
      "Exception/Exclusion": "Treatment modalities may be omitted if contraindicated.",
      "Document required": "Records of regularly scheduled appointments, follow-up evaluations, treatment duration, response, and at least two qualifying nonoperative modalities.",
      "Source text": "CMM-609.5: Discogenic Lower Back Pain/Degenerative Disc Disease."
    },
    {
      "Criterion ID": "18",
      "Criterion": "There is no unmanaged significant mental or behavioral health disorder.",
      "Condition/Indication": "CMM-609.5; applicable degenerative spondylolisthesis, spondylolysis, DDD, or adult deformity indications",
      "Logic": "AND",
      "Threshold": null,
      "Exception/Exclusion": "Examples include major depressive disorder, chronic pain syndrome, secondary gain, opioid use disorder, and alcohol use disorder.",
      "Document required": "Mental and behavioral health assessment and documentation that significant disorders are absent or managed.",
      "Source text": "CMM-609.5 requires absence of unmanaged significant mental and/or behavioral health disorders."
    },
    {
      "Criterion ID": "19",
      "Criterion": "Nicotine-free status is documented.",
      "Condition/Indication": "CMM-609.4 and CMM-609.5; applicable lumbar fusion indication",
      "Logic": "AND; either never-smoker status OR verified abstinence with normal cotinine testing",
      "Threshold": "Abstinence for at least 6 weeks before planned surgery",
      "Exception/Exclusion": "The never-smoker alternative does not require the 6-week abstinence period or cotinine testing.",
      "Document required": "Either documentation that the individual is a never-smoker, or documentation of no smoking, smokeless tobacco, or nicotine replacement therapy for at least 6 weeks before surgery with serum, urinary, or saliva cotinine testing within the normal range for the performing laboratory.",
      "Source text": "CMM-609.4 and CMM-609.5 nicotine-free status criteria."
    },
    {
      "Criterion ID": "20",
      "Criterion": "The applicable procedure-specific lumbar fusion criteria must be satisfied in addition to the three-column osteotomy criteria.",
      "Condition/Indication": "Adjacent Segment Disease with Three-Column Osteotomy",
      "Logic": "AND; CMM-609.4 OR CMM-609.5 depending on whether decompression is performed",
      "Threshold": null,
      "Exception/Exclusion": null,
      "Document required": "Complete clinical, imaging, operative, prior fusion, conservative-treatment, mental/behavioral health, and nicotine-status documentation applicable to the selected fusion pathway.",
      "Source text": "CMM-609.2 requires criteria from the applicable procedure-specific lumbar fusion section; CMM-609.6 requires CMM-609.4 or CMM-609.5 criteria for adjacent segment disease."
    }
  ],
  "Non-Indications": [],
  "Important criteria & exceptions": [
    "The three-column osteotomy must be performed in addition to fusion.",
    "For adjacent segment disease, the prior adjacent-level lumbar fusion must have been performed at least 6 months before the requested surgery.",
    "The applicable CMM-609.4 lumbar fusion-with-decompression or CMM-609.5 lumbar fusion-without-decompression criteria must also be met.",
    "For actual instability, imaging criteria are not required when instability is created and/or identified intraoperatively.",
    "For anticipated iatrogenic instability, corpectomy must remove at least one-third of the vertebral body; osteophyte resection alone does not qualify.",
    "Nicotine-free status may be documented by either never-smoker status or at least 6 weeks of abstinence validated by normal objective cotinine testing."
  ]
}

