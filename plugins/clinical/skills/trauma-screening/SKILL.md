---
name: "trauma-screening"
description: "Use when screening for PTSD and trauma-related symptoms (intrusive memories, flashbacks, nightmares, avoidance, hypervigilance, emotional numbing), patient reports traumatic exposure, assessing trauma severity, or using trauma-informed approaches. Provides PC-PTSD-5 (brief) and PCL-5 (comprehensive) assessments."
---

# Trauma Screening

## Description

This skill helps administer and interpret validated PTSD and trauma screening instruments. The PC-PTSD-5 serves as a brief initial screener, while the PCL-5 provides comprehensive assessment of PTSD symptom severity aligned with DSM-5 criteria.

**Clinical Context:** These tools help identify probable PTSD, quantify symptom severity, track treatment response, and support clinical decision-making. They are support tools that supplement, not replace, comprehensive trauma-informed clinical evaluation.

**⚠️ TRAUMA-INFORMED APPROACH REQUIRED:** All trauma screening must follow trauma-informed principles. See [references/trauma-informed-approach.md](references/trauma-informed-approach.md) for essential guidance.

## Quick Reference: Assessment Selection

| Assessment | Items | Time | Purpose | Cutoff | When to Use |
|------------|-------|------|---------|--------|-------------|
| **PC-PTSD-5** | 5 | 1-2 min | Brief screen | ≥4 (consider ≥3 for women) | Primary care, triage, initial screening |
| **PCL-5** | 20 | 5-10 min | Comprehensive assessment | 31-33 | After positive PC-PTSD-5, treatment monitoring |

**Decision guide:** Start with PC-PTSD-5 for quick screening. If score ≥4 (or ≥3 where a lower cut-point is used, e.g., women when evaluation resources allow), administer full PCL-5. See [references/screening-comparison.md](references/screening-comparison.md) for detailed guidance.

### Assessment Selection Decision Tree

```dot
digraph assessment_selection {
    rankdir=LR;
    node [shape=box, style=rounded];

    start [label="Trauma\nExposure\nReported", shape=ellipse];
    time_check [label="Time/setting?", shape=diamond];
    pc_ptsd [label="PC-PTSD-5\n(1-2 min)\n5 questions", style="filled", fillcolor=lightblue];
    pc_result [label="PC-PTSD-5\nscore ≥4?\n(≥3 if lower\ncut-point used)", shape=diamond];
    pcl5 [label="PCL-5\n(5-10 min)\n20 items", style="filled", fillcolor=lightgreen];
    monitor [label="Negative Screen\nRoutine\nMonitoring", style="filled", fillcolor=gray90];
    direct_pcl [label="PCL-5 Directly\n(comprehensive)", style="filled", fillcolor=lightgreen];

    start -> time_check;
    time_check -> pc_ptsd [label="Brief\nscreening"];
    time_check -> direct_pcl [label="Full\nassessment\nneeded"];
    pc_ptsd -> pc_result;
    pc_result -> pcl5 [label="yes"];
    pc_result -> monitor [label="no"];
}
```

## Usage

**Example requests:** "Screen for PTSD", "Administer PCL-5", "Score trauma screening", "Interpret PTSD results"

## Quick Reference: Severity Levels

### PC-PTSD-5 Interpretation
- **0-3:** Negative screen at the standard cut-point - routine monitoring
- **≥4:** Positive screen - Administer full PCL-5 for comprehensive assessment
- **3:** Treat as positive if using the lower cut-point (National Center for PTSD: consider for women in settings where evaluation resources are available)

### PCL-5 Severity Bands (local convention)
*These bands are not published by the National Center for PTSD; the only published threshold is the 31-33 cut-point for probable PTSD. Use them for workflow triage only.*
- **0-30:** Subclinical/mild - Watchful waiting, psychoeducation
- **31-44:** Moderate PTSD - Evidence-based trauma therapy recommended
- **45-59:** Severe PTSD - Active treatment strongly recommended, specialty referral
- **≥60:** Extreme PTSD - Immediate intervention, consider higher level of care

**Treatment response:** ≥10-point decrease = indicator of response (National Center for PTSD); a post-treatment score <28 may indicate clinically significant change (Marx et al., 2022)

For detailed severity interpretations and treatment recommendations, see [references/severity-levels.md](references/severity-levels.md)

## Interactive Administration (Optional)

Use this mode when the clinician says "start" or "administer" the PC-PTSD-5/PCL-5.

1. Confirm readiness, use a trauma-informed approach, and remind the patient they can pause or skip questions.
2. Explain the time frame and response scale for the selected instrument.
3. Ask one item at a time (verbatim from the asset file) and wait for a response before continuing.
4. Accept numeric or verbal responses; if unclear or out of range, ask for clarification.
5. If the patient becomes distressed or safety concerns arise, pause and follow trauma-informed safety guidance before continuing.
6. After the final item, calculate totals (and cluster scores for PCL-5), interpret severity, and provide next-step guidance.
7. Offer a brief documentation summary if requested.

## Assessment Administration

### PC-PTSD-5 (Primary Care PTSD Screen for DSM-5)

**Complete assessment details:** [assets/pc-ptsd-5.md](assets/pc-ptsd-5.md)

**Quick Facts:**
- 5 binary (Yes/No) questions covering DSM-5 PTSD symptom clusters
- Score 1 point for each "Yes" response
- Cut-point ≥4: best balance of false negatives and false positives overall and for men (National Center for PTSD); consider ≥3 for women where evaluation resources allow
- Original validation (Prins 2016): ≥3 sensitivity 0.95 / specificity 0.85; ≥4 sensitivity 0.83 / specificity 0.91
- Positive screen indicates need for full PTSD assessment (PCL-5)
- Requires trauma exposure; not administered if no trauma history

**Items (1 point each for "Yes"):**
1. Nightmares/intrusive thoughts about trauma
2. Avoidance of trauma reminders
3. Hypervigilance/easily startled
4. Detachment/numbing
5. Guilt/self-blame

**Next Steps:**
- Score below the cut-point: Monitor, reassess if symptoms emerge
- Score ≥4 (or ≥3 with the lower cut-point): **Administer full PCL-5** for comprehensive assessment

### PCL-5 (PTSD Checklist for DSM-5)

**Complete assessment details:** [assets/pcl-5.md](assets/pcl-5.md)

**Quick Facts:**
- 20 items mapping to DSM-5 PTSD criteria (0-4 Likert scale)
- Total score range: 0-80
- Cut-point 31-33: Probable PTSD (lower end for screening, higher end for provisional diagnosis; clinical interview required to confirm)
- Tracks symptom severity and treatment response
- Can assess DSM-5 diagnostic criteria via cluster analysis

**Symptom Clusters:**
- **Cluster B (Items 1-5):** Intrusion symptoms (range 0-20)
- **Cluster C (Items 6-7):** Avoidance (range 0-8)
- **Cluster D (Items 8-14):** Negative cognitions/mood (range 0-28)
- **Cluster E (Items 15-20):** Arousal/reactivity (range 0-24)

**DSM-5 Provisional Diagnosis Criteria:**
- ≥1 Cluster B item rated ≥2 (Moderately or higher)
- ≥1 Cluster C item rated ≥2
- ≥2 Cluster D items rated ≥2
- ≥2 Cluster E items rated ≥2

**Clinical Cutoffs:**
- Total score 31-33 or higher: Probable PTSD (clinical interview required for formal diagnosis)
- ≥10-point decrease: Indicator of treatment response (National Center for PTSD)
- Score <28 after treatment: May indicate clinically significant change (Marx et al., 2022)

## Clinical Decision-Making

### Trauma-Informed Response Pathway

```dot
digraph trauma_response {
    rankdir=TB;
    node [shape=box, style=rounded];

    positive [label="Positive Screen\nPC-PTSD-5 ≥4 (≥3)\nor\nPCL-5 ≥31-33", shape=ellipse, style="filled", fillcolor=yellow];

    assess_safety [label="Assess Safety:\n• Suicidal ideation?\n• Substance use?\n• Dissociation?", style="filled", fillcolor=orange];

    safety_concern [label="Immediate\nSafety Concern?", shape=diamond];

    crisis [label="CRISIS RESPONSE:\n• Safety protocol\n• Stabilization\n• Do not proceed\n  with trauma work", style="filled", fillcolor=red, fontcolor=white];

    assess_severity [label="Assess PTSD\nSeverity\n(PCL-5 score;\nlocal bands)", style="filled", fillcolor=lightblue];

    mild [label="PCL-5 0-30\nMild/Subclinical", shape=box];
    moderate [label="PCL-5 31-44\nModerate", shape=box];
    severe [label="PCL-5 45-59\nSevere", shape=box];
    extreme [label="PCL-5 ≥60\nExtreme", shape=box];

    tx_mild [label="• Psychoeducation\n• Coping strategies\n• Monitor", style="filled", fillcolor=lightgreen];
    tx_moderate [label="• Trauma therapy\n  (PE, CPT, EMDR)\n• Medication option\n• Regular f/u", style="filled", fillcolor=yellow];
    tx_severe [label="• Combination tx\n• Specialty referral\n• Close monitoring", style="filled", fillcolor=orange];
    tx_extreme [label="• Immediate specialty\n• Higher LOC\n• Intensive tx", style="filled", fillcolor=red, fontcolor=white];

    positive -> assess_safety;
    assess_safety -> safety_concern;
    safety_concern -> crisis [label="yes"];
    safety_concern -> assess_severity [label="no"];

    assess_severity -> mild;
    assess_severity -> moderate;
    assess_severity -> severe;
    assess_severity -> extreme;

    mild -> tx_mild;
    moderate -> tx_moderate;
    severe -> tx_severe;
    extreme -> tx_extreme;
}
```

For structured clinical decision trees covering screening, treatment selection, safety assessment, and treatment monitoring, see [references/clinical-decision-trees.md](references/clinical-decision-trees.md)

**⚠️ Safety-First:** Assess for suicidal ideation (use suicide-screening), substance use, dissociation. Do NOT begin trauma work if safety concerns present.

**Evidence-Based Therapies:** PE, CPT, EMDR, TF-CBT

**Medications:** SSRIs (sertraline, paroxetine, fluoxetine), SNRI (venlafaxine)

## Safety Protocols

**⚠️ TRAUMA-INFORMED CARE REQUIRED:** Follow trauma-informed principles (safety/trust, voluntary participation, patient-controlled pacing, prepare for emotional reactions). See [references/trauma-informed-approach.md](references/trauma-informed-approach.md).

**Safety Assessment:** Screen for suicidal ideation (use the `suicide-screening` skill), assess current safety. Crisis intervention required.

**Crisis Resources:** 988 Lifeline, Text HOME to 741741, Veterans 988 Press 1, Emergency 911

**Escalate when:** Active SI, severe impairment, very high PCL-5 (≥60, local band), psychotic symptoms, severe self-harm

## Documentation

**PC-PTSD-5 template:** [assets/pc-ptsd-5.md](assets/pc-ptsd-5.md) - Include trauma exposure, item responses, score (0-5), result, next steps.

**PCL-5 template:** [assets/pcl-5.md](assets/pcl-5.md) - Include all 20 items (0-4), cluster subtotals, total score, severity, DSM-5 criteria met, provisional diagnosis, treatment recommendations, safety assessment.

## Limitations & Considerations

**Support tool, not diagnostic:** PCL-5 provides provisional diagnosis; clinical interview required. Scores require interpretation within trauma context. Cultural factors and dissociation affect reporting. Clinical judgment supersedes scores. Use collaborative, trauma-informed approach respecting autonomy and timing. See [references/trauma-informed-approach.md](references/trauma-informed-approach.md).

**Special Populations:** Military/veterans (combat context), complex trauma (developmental/relational impact), childhood trauma (attachment issues), recent trauma <1 month (acute stress vs PTSD).

**Comorbidity:** PTSD commonly co-occurs with depression (50%), substance use (30-50%), anxiety. Screen with the `depression-screening` skill, the `substance-screening` skill, the `anxiety-screening` skill. Address in treatment planning.

## Workflow Integration

**Related workflows:** the `intake-interview` skill (comprehensive intake), the `treatment-planning` skill (trauma treatment plans), the `clinical-documentation` skill (progress notes).

## Additional Resources

**For detailed guidance, see:**
- **[references/severity-levels.md](references/severity-levels.md)** - Complete severity interpretations for PC-PTSD-5 and PCL-5
- **[references/screening-comparison.md](references/screening-comparison.md)** - When to use PC-PTSD-5 vs PCL-5
- **[references/clinical-decision-trees.md](references/clinical-decision-trees.md)** - Treatment selection, monitoring, and escalation
- **[references/trauma-informed-approach.md](references/trauma-informed-approach.md)** - Essential trauma-informed screening techniques

## References

**PC-PTSD-5:**
- Prins A, Bovin MJ, Smolenski DJ, et al. The Primary Care PTSD Screen for DSM-5 (PC-PTSD-5): Development and evaluation within a veteran primary care sample. J Gen Intern Med. 2016;31(10):1206-1211.
- National Center for PTSD. Primary Care PTSD Screen for DSM-5 (PC-PTSD-5). https://www.ptsd.va.gov/professional/assessment/screens/pc-ptsd.asp

**PCL-5:**
- Weathers FW, Litz BT, Keane TM, Palmieri PA, Marx BP, Schnurr PP. The PTSD Checklist for DSM-5 (PCL-5). National Center for PTSD, 2013.
- Bovin MJ, et al. Psychometric properties of the PTSD Checklist for Diagnostic and Statistical Manual of Mental Disorders–Fifth Edition (PCL-5) in veterans. Psychological Assessment. 2016;28(11):1379-1391.
- National Center for PTSD. PTSD Checklist for DSM-5 (PCL-5). https://www.ptsd.va.gov/professional/assessment/adult-sr/ptsd-checklist.asp

**Public domain - VA National Center for PTSD, freely available for clinical and research use**
