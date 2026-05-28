# STANDARD OPERATING PROCEDURE

## QUALITY MANAGEMENT SYSTEM

**Company:** PTP CNC Toolings Private Limited  
**Document No:** PTP/SOP/QMS/001  
**Revision:** 00  
**Effective Date:** 28-05-2026  
**Page:** 1 of [X]  
**Prepared By:** Quality Manager  
**Reviewed By:** Production Manager  
**Approved By:** Managing Director  

---

## 1. PURPOSE

To establish, implement, and maintain a Quality Management System (QMS) that ensures all products manufactured by PTP CNC Toolings meet customer requirements, applicable standards (DIN, ISO, JIS), and achieve Zero Defect objectives as per ZED certification requirements.

---

## 2. SCOPE

This SOP applies to all quality-related activities at PTP CNC Toolings Private Limited, including:
- Incoming raw material inspection
- In-process inspection during CNC machining, grinding, and heat treatment
- Final inspection of finished tool holders, boring bars, collets, and accessories
- Calibration of measuring instruments
- Non-conformance management
- Customer complaint handling
- Supplier quality management

---

## 3. REFERENCES

- ISO 9001:2015 - Quality Management Systems
- DIN 69871 - Tool Holders with taper shank (BT Series)
- DIN 69880 - VDI Tool Holders for CNC Turning Centers
- ISO 15488 - Collets (ER Series)
- IS/ISO 10012 - Measurement Management Systems
- ZED Certification Scheme Guidelines (Ministry of MSME)

---

## 4. DEFINITIONS

| Term | Definition |
|------|-----------|
| QMS | Quality Management System |
| NCR | Non-Conformance Report |
| CAPA | Corrective Action & Preventive Action |
| FAI | First Article Inspection |
| SPC | Statistical Process Control |
| CMM | Coordinate Measuring Machine |
| TIR | Total Indicated Runout |
| OTD | On-Time Delivery |
| PPM | Parts Per Million (defect measurement) |

---

## 5. RESPONSIBILITIES

| Role | Responsibility |
|------|---------------|
| Managing Director | Overall responsibility for QMS; Approve Quality Policy |
| Quality Manager | Implement & maintain QMS; Conduct audits; Manage calibration |
| Production Manager | Ensure adherence to quality procedures during manufacturing |
| CNC Operators | Perform self-inspection; Report non-conformances |
| Inspection Team | Conduct incoming, in-process, and final inspections |
| Stores In-charge | Ensure proper storage and identification of materials |

---

## 6. QUALITY POLICY

*"PTP CNC Toolings Private Limited is committed to manufacturing precision tooling systems of the highest quality that meet or exceed customer expectations. We strive for Zero Defects through continuous improvement, employee development, and investment in advanced technology, while ensuring Zero Effect on the environment."*

---

## 7. PROCEDURE

### 7.1 INCOMING RAW MATERIAL INSPECTION

**Applicable Materials:** Alloy Steel Bars (SAE 8620, SAE 4140, EN24, EN31), Spring Steel, Carbide Inserts

| Step | Activity | Responsible | Records |
|------|----------|-------------|---------|
| 1 | Receive material with supplier's test certificate (MTC) | Stores | GRN (Goods Receipt Note) |
| 2 | Verify material identification (heat number, grade marking) | QC Inspector | Incoming Inspection Report |
| 3 | Check dimensional conformity (diameter, length) using vernier/micrometer | QC Inspector | Incoming Inspection Report |
| 4 | Verify hardness using portable hardness tester | QC Inspector | Hardness Test Report |
| 5 | If required, send sample for chemical composition analysis | QC Inspector | Chemical Analysis Report |
| 6 | Accept/Reject material and update status | QC Inspector | Material Status Tag (Green/Red) |
| 7 | Store accepted material in designated raw material area | Stores | Bin Card / ERP Entry |

**Acceptance Criteria for Raw Materials:**

| Material | Hardness (Incoming) | Diameter Tolerance | Surface Condition |
|----------|--------------------|--------------------|-------------------|
| SAE 8620 | 180-220 BHN | +0/-1.0 mm | Free from cracks, scale |
| SAE 4140 (EN19) | 200-240 BHN | +0/-1.0 mm | Free from cracks, scale |
| EN24 | 250-300 BHN | +0/-1.0 mm | Free from cracks, scale |
| EN31 | 210-250 BHN | +0/-0.5 mm | Free from cracks, pitting |

---

### 7.2 IN-PROCESS INSPECTION

#### 7.2.1 CNC Turning Stage

| Inspection Point | Parameter | Instrument | Tolerance | Frequency |
|-----------------|-----------|------------|-----------|-----------|
| After rough turning | OD, Length, Face | Vernier Caliper | +/- 0.1 mm | Every 5th piece |
| After finish turning | OD, ID, Shoulders | Micrometer, Bore Gauge | +/- 0.02 mm | Every piece |
| Taper bore (BT40) | Taper angle, Gauge line | Taper Gauge / CMM | As per DIN 69871 | Every piece |
| Thread | Thread pitch, major dia | Thread gauge (Go/No-Go) | ISO tolerance | Every piece |

#### 7.2.2 CNC Milling Stage

| Inspection Point | Parameter | Instrument | Tolerance | Frequency |
|-----------------|-----------|------------|-----------|-----------|
| Keyway | Width, Depth | Pin gauge, Depth mic | +0.01/-0 mm | Every piece |
| Drive slots | Position, Width | CMM / Profile projector | +/- 0.02 mm | Every piece |
| Flange dimensions | Thickness, Flatness | Micrometer, DTI | +/- 0.01 mm | Every piece |

#### 7.2.3 Grinding Stage

| Inspection Point | Parameter | Instrument | Tolerance | Frequency |
|-----------------|-----------|------------|-----------|-----------|
| OD Grinding | Diameter, Cylindricity | Micrometer, Roundness tester | 0.005 mm | Every piece |
| ID Grinding (Taper) | Taper accuracy, Surface finish | CMM, Surface tester | IT5-IT6 | Every piece |
| Surface Grinding | Flatness, Parallelism | DTI on surface plate | 0.005 mm | Every piece |

#### 7.2.4 After Heat Treatment

| Inspection Point | Parameter | Instrument | Tolerance | Frequency |
|-----------------|-----------|------------|-----------|-----------|
| Case Hardening | Surface Hardness | Rockwell Hardness Tester | 58-62 HRC | Every batch |
| Case Depth | Effective case depth | Micro hardness tester (cross section) | 0.8-1.2 mm | Per heat lot |
| Distortion | Key dimensions | Micrometer | Within grinding allowance | Every piece |

---

### 7.3 FINAL INSPECTION

**Applicable to all finished products before dispatch:**

| S.No | Parameter | Requirement | Instrument | Accept/Reject Criteria |
|------|-----------|-------------|------------|----------------------|
| 1 | Taper Accuracy (BT shanks) | DIN 69871 / ISO 7388 | Taper Gauge + CMM | Blue contact >80% |
| 2 | Concentricity / TIR | <= 0.005 mm (standard) | Concentricity Tester | As per product spec |
| 3 | Surface Hardness | 58-62 HRC (case hardened parts) | Rockwell Tester | Within range |
| 4 | Surface Finish | Ra 0.4 - Ra 0.8 (ground surfaces) | Surface Roughness Tester | As per drawing |
| 5 | Pull Stud Thread | Correct thread, depth | Thread gauge, Depth mic | Go/No-Go pass |
| 6 | Clamping Function | Collet clamping force | Functional test | Proper grip |
| 7 | Balance Quality | G2.5 at rated RPM | Balancing machine | Within G2.5 |
| 8 | Visual Inspection | No dents, scratches, rust | Visual | No defects |
| 9 | Black Oxide Coating | Uniform, adherent | Visual + Adhesion test | No peeling |
| 10 | Marking/Engraving | Correct part no., size | Visual | Legible, correct |

---

### 7.4 CALIBRATION MANAGEMENT

| S.No | Instrument | Calibration Frequency | Calibrated By | Traceability |
|------|------------|----------------------|---------------|--------------|
| 1 | CMM | Annually | NABL accredited lab | National Standards |
| 2 | Micrometers (0-25 to 75-100) | 6 months | In-house / External | Slip Gauge Sets |
| 3 | Vernier Calipers | 6 months | In-house | Master gauges |
| 4 | Bore Gauges | 6 months | In-house | Setting Rings |
| 5 | Hardness Tester | Annually | NABL accredited lab | Standard Test Blocks |
| 6 | Surface Roughness Tester | Annually | Manufacturer/NABL lab | Reference specimens |
| 7 | Dial Test Indicators | 6 months | In-house | Master DTI |
| 8 | Taper Gauges | Annually | External | Master Taper |
| 9 | Thread Gauges (Go/No-Go) | Annually | External | National Standards |
| 10 | Slip Gauge Set | 2 years | NABL accredited lab | National Standards |

**Calibration Procedure:**
1. Maintain a Master Calibration Schedule (PTP/QC/CAL/001)
2. Calibrate instruments as per schedule
3. Affix calibration sticker with date and next due date
4. Maintain calibration records
5. If out of calibration, quarantine all products inspected since last known good calibration
6. Reject/dispose instruments beyond repair

---

### 7.5 NON-CONFORMANCE MANAGEMENT

**Procedure:**

```
Detection of Non-Conformance
        |
        v
Segregate & Tag (Red Tag)
        |
        v
Record in NCR Register (NCR No., Date, Description)
        |
        v
Disposition Decision:
    - Rework (if feasible)
    - Use as-is (with customer approval)
    - Scrap
        |
        v
Root Cause Analysis (5-Why / Fishbone)
        |
        v
Corrective Action Implementation
        |
        v
Verification of Effectiveness
        |
        v
Close NCR
```

**NCR Classification:**

| Category | Definition | Example |
|----------|-----------|---------|
| Critical | Affects safety or function | Wrong taper angle, insufficient hardness |
| Major | Fails to meet specification | Dimension out of tolerance beyond rework |
| Minor | Cosmetic or marginal deviation | Minor surface blemish, slight marking misalignment |

---

### 7.6 CUSTOMER COMPLAINT HANDLING

| Step | Activity | Timeline | Responsible |
|------|----------|----------|-------------|
| 1 | Receive complaint (written/verbal) | Day 0 | Sales/QC |
| 2 | Log in Customer Complaint Register | Within 24 hours | QC Manager |
| 3 | Acknowledge receipt to customer | Within 24 hours | Sales |
| 4 | Investigate root cause | Within 3 days | QC + Production |
| 5 | Implement immediate containment | Within 24 hours | Production |
| 6 | Send 8D Report / CAPA to customer | Within 7 days | QC Manager |
| 7 | Implement permanent corrective action | Within 15 days | Production |
| 8 | Verify effectiveness | 30 days after | QC Manager |
| 9 | Close complaint | After verification | QC Manager |

---

### 7.7 SUPPLIER QUALITY MANAGEMENT

**Supplier Evaluation Criteria:**

| Parameter | Weightage | Scoring (1-5) |
|-----------|-----------|---------------|
| Quality of material supplied | 30% | Based on rejection rate |
| Delivery performance | 25% | Based on OTD |
| Price competitiveness | 20% | Market comparison |
| Test certificate accuracy | 15% | Verification results |
| Response to complaints | 10% | Timeliness of response |

**Supplier Rating:**
- A Grade: >= 80% (Preferred supplier)
- B Grade: 60-79% (Acceptable, improvement needed)
- C Grade: < 60% (Phase out / Develop alternative)

---

## 8. QUALITY OBJECTIVES & KPIs

| S.No | KPI | Target | Review Frequency |
|------|-----|--------|-----------------|
| 1 | Customer Complaint Rate | < 2 per quarter | Monthly |
| 2 | Internal Rejection Rate | < 1% | Weekly |
| 3 | On-Time Delivery | > 95% | Monthly |
| 4 | First Pass Yield | > 98% | Weekly |
| 5 | Supplier Rejection Rate | < 0.5% | Monthly |
| 6 | Calibration Compliance | 100% | Monthly |
| 7 | CAPA Closure within timeline | 100% | Monthly |

---

## 9. RECORDS

| S.No | Record | Format No. | Retention Period |
|------|--------|------------|-----------------|
| 1 | Incoming Inspection Report | PTP/QC/F-001 | 3 years |
| 2 | In-Process Inspection Report | PTP/QC/F-002 | 3 years |
| 3 | Final Inspection Report | PTP/QC/F-003 | 5 years |
| 4 | Non-Conformance Report | PTP/QC/F-004 | 3 years |
| 5 | Customer Complaint Register | PTP/QC/F-005 | 5 years |
| 6 | Calibration Records | PTP/QC/F-006 | 5 years |
| 7 | Supplier Evaluation Records | PTP/QC/F-007 | 3 years |
| 8 | Management Review Minutes | PTP/QC/F-008 | 5 years |

---

## 10. REVISION HISTORY

| Rev. No. | Date | Description of Change | Approved By |
|----------|------|----------------------|-------------|
| 00 | 28-05-2026 | Initial release | MD |

---

*End of Document*
