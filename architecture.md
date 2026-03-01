# System Architecture: SurakshaVahak-Info 🛡️

The architecture of **SurakshaVahak-Info** is designed to bridge the gap between **Static Schedules** (trains/events) and **Dynamic Safety** (police deployment). It follows a modular **Data → Intelligence → Action** pipeline.

---

## **1. Data Acquisition Layer**
This layer gathers the "Ingredients for Chaos" before they happen:
* **Railway Schedule Intake:** Fetches train names, platform numbers, and arrival times to identify overlaps.
* **Hype-Event Tracker:** Monitors release dates for high-demand products (e.g., gaming consoles, flagship phones) and their store locations.
* **Sentiment & Signal Analysis:** Scans social media and news for potential misinformation or "flash-mob" style gatherings.

---

## **2. The Conflict Logic Engine (Core AI)**
This is the "Brain" of the system. Instead of general monitoring, it runs specific **Conflict Heuristics**:
* **The Identity Filter:** Automatically flags trains with near-identical names (e.g., *Rajdhani Express* vs. *Rajdhani Special*) arriving in the same window.
* **The Temporal Buffer:** Checks if the gap between two major arrivals is less than the safe "clearance time" for a specific station's capacity.
* **Hype-to-Space Ratio:** Calculates if a store’s physical footprint can handle the predicted crowd based on digital "hype" levels.

---

## **3. Risk Scoring & Alerting**
* **Crowd Risk Score (CRS):** A weighted 0–100 score. 
    * **Low (0-40):** Normal operations.
    * **Medium (41-70):** Potential confusion; monitor closely.
    * **High (71+):** Triggered by name confusion + high density; immediate action required.
* **Warning Distribution:** Sends real-time JSON payloads to the Authority Dashboard and push notifications to ground-duty officers.

---

## **4. Preventive Action Layer**
The final output provides **Tactical Suggestions** to authorities:
* **Announcement Correction:** Recommending the Station Master change a confusing announcement to prevent a platform rush.
* **Pre-emptive Barricading:** Deploying police to "Flashpoint Zones" 30 minutes before the predicted surge.

---

## **Technology Stack**

| Component | Technology |
| :--- | :--- |
| **Backend** | Python (FastAPI) |
| **Analysis** | Logic-Based Heuristics & Pattern Matching |
| **Data Format** | JSON (Simulated API) |
| **Frontend** | HTML5 / CSS / JavaScript (Vanilla) |

---