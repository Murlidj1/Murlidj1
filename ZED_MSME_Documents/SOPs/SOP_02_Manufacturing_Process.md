# STANDARD OPERATING PROCEDURE

## MANUFACTURING PROCESS CONTROL

**Company:** PTP CNC Toolings Private Limited  
**Document No:** PTP/SOP/MFG/001  
**Revision:** 00  
**Effective Date:** 28-05-2026  
**Prepared By:** Production Manager  
**Reviewed By:** Quality Manager  
**Approved By:** Managing Director  

---

## 1. PURPOSE

To define and control all manufacturing processes involved in the production of CNC tool holders, boring systems, collets, and precision tooling accessories at PTP CNC Toolings Private Limited, ensuring consistent product quality and adherence to Zero Defect principles.

---

## 2. SCOPE

This SOP covers the complete manufacturing process flow from raw material receipt to finished product packaging for the following product families:
- BT30/BT40/BT50 Tool Holders
- VDI Tool Holders (DIN 69880)
- ER Collet Chucks and Collets
- Boring Bars (Rough, Finish, Micro, Fine Boring)
- Anti-Vibration Tooling
- Mandrels, Adapters, and Accessories

---

## 3. PROCESS FLOW CHART

```
RAW MATERIAL RECEIPT (Alloy Steel Bars: SAE 8620, EN19, EN24, EN31)
        |
        v
INCOMING INSPECTION (Hardness, Dimensions, Visual, MTC Verification)
        |
        v
RAW MATERIAL STORAGE (Grade-wise segregation with identification)
        |
        v
MATERIAL ISSUE TO PRODUCTION (Against Job Card / Work Order)
        |
        v
SAWING / CUTTING TO LENGTH (Band Saw Machine)
        |
        v
CNC TURNING - STAGE 1 (Rough Turning: OD, ID, Facing)
        |
        v
CNC TURNING - STAGE 2 (Finish Turning: Taper, Threads, Grooves)
        |
        v
CNC MILLING (Keyways, Drive Slots, Flange Features)
        |
        v
DEBURRING & CLEANING
        |
        v
HEAT TREATMENT (Case Hardening / Through Hardening + Tempering)
        |
        v
POST-HEAT TREATMENT INSPECTION (Hardness, Distortion Check)
        |
        v
CNC GRINDING (ID Taper Grinding, OD Grinding, Surface Grinding)
        |
        v
FINISHING OPERATIONS (Lapping, Honing if required)
        |
        v
BLACK OXIDE COATING / SURFACE TREATMENT
        |
        v
ASSEMBLY (Multi-component products)
        |
        v
FINAL INSPECTION & TESTING (CMM, Concentricity, Balance)
        |
        v
MARKING / ENGRAVING (Part No., Size, Brand)
        |
        v
PACKAGING (VCI Paper, Foam, Carton Box)
        |
        v
DISPATCH TO CUSTOMER
```

---

## 4. DETAILED PROCESS DESCRIPTIONS

### 4.1 RAW MATERIAL CUTTING

**Machine:** Horizontal Band Saw Machine  
**Material:** Alloy Steel Round Bars (dia. 30mm to 150mm)  

| Parameter | Specification |
|-----------|--------------|
| Cutting Speed | As per material grade |
| Coolant | Soluble oil (5-8% concentration) |
| Cut Length Tolerance | +2/-0 mm (for machining allowance) |
| Blade Type | Bi-metal blade |

**Procedure:**
1. Verify material grade and heat number from identification tag
2. Set cut length as per job card (include machining allowance)
3. Ensure coolant flow before starting cut
4. Cut material and deburr cut face
5. Mark heat number on cut piece with electric engraver
6. Place in WIP tray with job card

---

### 4.2 CNC TURNING

**Machines:** CNC Turning Centers (2-axis/3-axis)  
**Applicable Products:** All tool holders, adapters, boring bars

#### Stage 1: Rough Turning

| Parameter | Specification |
|-----------|--------------|
| Cutting Speed | 150-250 m/min (depending on material) |
| Feed Rate | 0.2-0.4 mm/rev (roughing) |
| Depth of Cut | 2-4 mm per pass |
| Coolant | Flood coolant (soluble oil 5-8%) |
| Insert Grade | Coated carbide (P20-P30 for steel) |
| Machining Allowance Left | 0.3-0.5 mm per side for finishing |

**Operations:**
- OD rough turning to near-net shape
- ID rough boring (for taper bore)
- Face turning to length
- Centre drilling (if required for grinding support)

#### Stage 2: Finish Turning

| Parameter | Specification |
|-----------|--------------|
| Cutting Speed | 200-350 m/min |
| Feed Rate | 0.05-0.15 mm/rev (finishing) |
| Depth of Cut | 0.1-0.3 mm per pass |
| Surface Finish Target | Ra 1.6 or better |
| Insert Grade | Cermet / Fine-grain carbide |

**Operations:**
- Finish OD turning to tolerance
- BT Taper rough boring (leave grinding allowance 0.1-0.15 mm)
- Thread cutting (metric/fine threads for drawbar)
- Grooving and under-cutting
- Chamfering all edges

**Critical Dimensions (Example: BT40 Tool Holder):**

| Feature | Dimension | Tolerance |
|---------|-----------|-----------|
| Taper Bore | 7:24 taper (BT40) | Gauge line per DIN 69871 |
| Flange OD | 63 mm | +0/-0.013 mm |
| Shank OD (ground later) | Leave +0.3 grinding stock | - |
| Thread (Drawbar) | M16 x 2P | 6H tolerance |
| Overall Length | As per variant | +/- 0.1 mm |

---

### 4.3 CNC MILLING

**Machines:** CNC Vertical Machining Centers (3-axis/4-axis)  
**Applicable Products:** Tool holders (drive slots, keyways), VDI holders

| Parameter | Specification |
|-----------|--------------|
| Spindle Speed | 2000-8000 RPM (based on cutter dia.) |
| Feed Rate | 200-600 mm/min |
| Coolant | Through-spindle or flood coolant |
| Cutter Type | Carbide end mills, slot drills |

**Operations:**
- Drive slot milling (2 nos. on BT holders)
- Keyway cutting (on collet chucks)
- Flange pocket milling
- VDI serration cutting (gear-tooth profile per DIN 69880)
- Coolant hole drilling

**Critical Features:**

| Feature | Specification | Tolerance |
|---------|--------------|-----------|
| Drive Slot Width | 16 mm (BT40) | +0.02/-0 mm |
| Drive Slot Depth | Per DIN 69871 | +/- 0.05 mm |
| Drive Slot Position | 180 deg. apart | +/- 0.05 mm |
| VDI Serration | Module as per DIN 69880 | Profile within tolerance |
| Keyway Width | Per standard | JS9 tolerance |

---

### 4.4 HEAT TREATMENT

**Equipment:** Sealed Quench Furnace, Tempering Furnace, Oil Quench Tank  
**Applicable to:** All tool holders, collets, boring bars

#### 4.4.1 Case Hardening (For SAE 8620 / 20CrMnTi components)

| Parameter | Specification |
|-----------|--------------|
| Carburizing Temperature | 900-930 deg.C |
| Carburizing Time | 4-8 hours (based on case depth requirement) |
| Carbon Potential | 0.8-0.9% |
| Quenching Media | Oil (60-80 deg.C) |
| Tempering Temperature | 150-180 deg.C |
| Tempering Time | 2 hours minimum |
| Target Surface Hardness | 58-62 HRC |
| Target Core Hardness | 30-40 HRC |
| Effective Case Depth | 0.8-1.2 mm |

#### 4.4.2 Through Hardening (For EN24, EN19 components)

| Parameter | Specification |
|-----------|--------------|
| Austenitizing Temperature | 830-860 deg.C (EN24) / 840-870 deg.C (EN19) |
| Soaking Time | 1 hour per 25mm section |
| Quenching Media | Oil |
| Tempering Temperature | 200-600 deg.C (based on required hardness) |
| Target Hardness | 40-50 HRC (boring bars) |

**Heat Treatment Procedure:**
1. Clean components (remove oil, chips)
2. Load in furnace with proper spacing for uniform heating
3. Heat to austenitizing/carburizing temperature
4. Hold at temperature for specified time
5. Quench in oil bath
6. Temper at specified temperature
7. Air cool to room temperature
8. Check hardness on each piece
9. Record results in Heat Treatment Log

---

### 4.5 CNC GRINDING

**Machines:** CNC Internal Grinder, CNC Cylindrical Grinder, Surface Grinder  
**Purpose:** Achieve final precision dimensions and surface finish after hardening

#### 4.5.1 Internal (Taper) Grinding

| Parameter | Specification |
|-----------|--------------|
| Wheel Type | CBN / Aluminum Oxide |
| Wheel Speed | 30-45 m/s |
| Workpiece Speed | 100-200 RPM |
| Infeed | 0.002-0.005 mm per pass (finishing) |
| Coolant | Neat cutting oil / Emulsion |
| Surface Finish | Ra 0.4 or better |
| Taper Accuracy | AT3 grade per ISO 1947 |

**Verification:** Taper gauge with blue contact test (minimum 80% contact)

#### 4.5.2 External (Cylindrical) Grinding

| Parameter | Specification |
|-----------|--------------|
| Wheel Type | Aluminum Oxide / CBN |
| Wheel Speed | 30-35 m/s |
| Workpiece Speed | 150-300 RPM |
| Infeed | 0.005-0.01 mm per pass |
| Surface Finish | Ra 0.4 - Ra 0.8 |
| Roundness | Within 0.003 mm |
| Cylindricity | Within 0.005 mm |

#### 4.5.3 Surface Grinding

| Parameter | Specification |
|-----------|--------------|
| Wheel Type | Aluminum Oxide |
| Table Speed | 10-20 m/min |
| Cross Feed | 2-5 mm per pass |
| Down Feed | 0.01-0.02 mm per pass |
| Flatness | Within 0.005 mm |
| Parallelism | Within 0.005 mm |

---

### 4.6 BLACK OXIDE COATING

**Process:** Hot Black Oxide (Alkaline method)  
**Purpose:** Corrosion protection and aesthetic appearance

| Step | Process | Temperature | Time |
|------|---------|-------------|------|
| 1 | Degreasing (Alkaline cleaner) | 60-70 deg.C | 10-15 min |
| 2 | Water Rinse | Room temp | 2-3 min |
| 3 | Acid Pickling (HCl solution) | Room temp | 2-5 min |
| 4 | Water Rinse | Room temp | 2-3 min |
| 5 | Black Oxide Bath (NaOH + NaNO2) | 140-145 deg.C | 15-25 min |
| 6 | Water Rinse | Room temp | 2-3 min |
| 7 | Sealant / Oil Dip | Room temp | 5 min |
| 8 | Drying | Air dry | - |

**Quality Check:**
- Uniform black color (no patches, streaks)
- Adhesion test (scotch tape test - no peeling)
- No dimensional change (process is non-dimensional)

---

### 4.7 ASSEMBLY

**Applicable Products:** Multi-component boring systems, collet chucks with nuts, modular tooling

**Procedure:**
1. Verify all components are inspected and approved
2. Clean all mating surfaces
3. Apply light machine oil on moving parts
4. Assemble as per assembly drawing
5. Check functional operation (clamping, rotation)
6. Verify assembled dimensions
7. Record in Assembly Inspection Report

---

### 4.8 MARKING & ENGRAVING

**Method:** Laser Engraving / Electric Engraving  
**Information Marked:**
- Company name/logo
- Part number
- Size/Taper designation (e.g., BT40-ER32-100)
- Serial number (for traceability)

---

### 4.9 PACKAGING

| Product Type | Packaging Method |
|-------------|-----------------|
| Tool Holders | Individual plastic tube/case + VCI paper + carton box |
| Boring Bars | Foam-lined box + VCI paper |
| Collets | Plastic container + VCI paper |
| Sets/Systems | Custom foam-cut box + outer carton |
| Export orders | Vacuum sealed + wooden crate |

---

## 5. PROCESS CONTROL PARAMETERS SUMMARY

| Process | Critical Parameter | Control Method | Frequency |
|---------|-------------------|----------------|-----------|
| Turning | Taper accuracy, Dimensions | First piece + every 5th | Per batch |
| Milling | Slot width, Position | CMM measurement | Every piece |
| Heat Treatment | Hardness, Case depth | Hardness test | Every batch |
| Grinding | TIR, Surface finish, Diameter | Concentricity tester, Surface tester | Every piece |
| Coating | Adhesion, Appearance | Visual + Tape test | Per batch |

---

## 6. TOOLING & CONSUMABLE MANAGEMENT

| Item | Change Criteria | Responsibility |
|------|----------------|---------------|
| Turning Inserts | After specified number of components or visible wear | CNC Operator |
| Milling Cutters | After specified tool life or dimension drift | CNC Operator |
| Grinding Wheels | After dressing cycle count or surface finish deterioration | Grinding Operator |
| Coolant | Weekly concentration check; Replace monthly | Maintenance |

---

## 7. PREVENTIVE MAINTENANCE SCHEDULE

| Machine | Daily | Weekly | Monthly | Quarterly | Annual |
|---------|-------|--------|---------|-----------|--------|
| CNC Lathe | Chip removal, coolant level, oil level | Way lube check, filter clean | Spindle bearing check | Axis backlash check | Full alignment check |
| CNC VMC | Chip removal, coolant level | Spindle taper wipe, filter | Tool magazine check | Ballscrew backlash | Full calibration |
| Grinder | Wheel dress, coolant check | Filter clean, diamond dresser check | Bearing temp. check | Spindle runout | Full alignment |
| Furnace | Temperature verification | Thermocouple check | Atmosphere check | Full calibration | Refractory inspection |

---

## 8. RECORDS

| Record | Format No. | Retention |
|--------|------------|-----------|
| Job Card / Work Order | PTP/MFG/F-001 | 3 years |
| CNC Program Register | PTP/MFG/F-002 | Permanent |
| In-Process Inspection Sheet | PTP/MFG/F-003 | 3 years |
| Heat Treatment Log | PTP/MFG/F-004 | 5 years |
| Tool Change Record | PTP/MFG/F-005 | 1 year |
| Machine Maintenance Record | PTP/MFG/F-006 | 3 years |
| Production Daily Report | PTP/MFG/F-007 | 1 year |

---

## 9. REVISION HISTORY

| Rev. | Date | Change Description | Approved |
|------|------|-------------------|----------|
| 00 | 28-05-2026 | Initial release | MD |

---

*End of Document*
