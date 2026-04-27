# FARMAI
## Crop Price Forecasting and Agricultural Market Insight System

### Final Year Project Report

Submitted for the award of the degree/course:

**[BCA / B.Sc. CS / MCA / Diploma - Edit as needed]**

Submitted by:

- **Name:** [Your Name]
- **Roll No.:** [Your Roll Number]
- **Registration No.:** [Your Registration Number]
- **Session:** [Academic Session]
- **Department:** [Department Name]
- **College:** [College Name]
- **University:** [University Name]

Guided by:

- **Project Guide:** [Faculty Name]
- **Designation:** [Designation]

Date of Submission:

- **Month / Year:** [Month Year]

---

## Certificate

This is to certify that the project report entitled **"FARMAI: Crop Price Forecasting and Agricultural Market Insight System"** is a bonafide work carried out by **[Student Name]** under my guidance and supervision for the award of **[Course / Degree Name]** during the academic session **[Year-Year]**.

To the best of my knowledge, this work has not been submitted elsewhere for the award of any degree, diploma, or certificate. The work presented in this report is original and based on the implementation, study, and analysis performed by the student.

Signature of Guide: ____________________

Name of Guide: ____________________

Signature of HOD: ____________________

Name of HOD: ____________________

Seal of Department / College

---

## Declaration

I hereby declare that the project entitled **"FARMAI: Crop Price Forecasting and Agricultural Market Insight System"** submitted by me is an original piece of work carried out under the supervision of **[Guide Name]**. This project report has been prepared by me and has not been submitted to any other institution or university for the award of any degree or diploma.

Wherever the contribution of others has been involved, every effort has been made to indicate this clearly with due reference and acknowledgement.

Signature of Student: ____________________

Name: ____________________

Date: ____________________

---

## Acknowledgement

I express my sincere gratitude to **[Guide Name]**, who guided me throughout the development of this project and helped me understand the practical application of programming, database handling, and web development in solving real-world problems. Their valuable suggestions, encouragement, and technical support were extremely helpful in the successful completion of this project.

I am thankful to the **Head of Department**, the faculty members of **[Department Name]**, and my college administration for providing the academic environment and facilities needed to complete this work. I also thank my friends and classmates for their feedback, support, and motivation during the design, coding, and documentation stages.

Finally, I am grateful to my family for their constant encouragement and support throughout the academic session. This project report is the result of collective encouragement, disciplined effort, and practical learning.

---

## Abstract

Agriculture plays a vital role in the Indian economy, and crop pricing remains one of the most critical concerns for farmers, traders, agricultural analysts, and policymakers. Market prices for agricultural commodities are affected by seasonal cycles, regional production behavior, climate conditions, and historical market trends. Most small and medium farmers do not have access to easy-to-understand digital tools that can help them estimate current price levels and future trends. This gap often affects decision-making related to sowing, harvesting, storage, and selling.

The project **FARMAI** is designed as a web-based agricultural decision-support system that estimates current crop prices and predicts future price movement for major crops in India. The system is implemented using **Python**, **Flask**, **SQLite**, **HTML**, and **CSS**. It combines a lightweight forecasting model with region-specific and climate-sensitive adjustments to generate meaningful price suggestions. The application accepts user inputs such as location, crop type, and climate condition. It then computes current estimated prices, stores observations in a database, and generates a 12-month future forecast.

The system also provides historical-style production summaries across states and regions using structured profile data stored in JSON format. A local database preserves observations entered through the application so that recent user-supplied values can influence future forecasts. This design improves continuity and makes the system semi-adaptive over time. Unlike a purely static dashboard, FARMAI supports interaction, storage, and repeated use.

This project demonstrates the practical integration of web development, data modeling, machine learning concepts, and database management in an agricultural application. It serves as a full final-year project in a real societal domain and can be extended further using live APIs, larger datasets, advanced models, and mobile integration.

**Keywords:** Agriculture, Forecasting, Flask, SQLite, Crop Price Prediction, Climate Condition, Data-Driven Web Application, India

---

## List of Figures

| Figure No. | Name of Figure | Page No. |
|---|---|---|
| Figure 1 | Architecture Diagram | |
| Figure 2 | System Data Flow Diagram | |
| Figure 3 | Database Schema of Observations Table | |
| Figure 4 | Home Page Interface | |
| Figure 5 | Input Form with Crop and Climate Selection | |
| Figure 6 | Current Price Summary and Table | |
| Figure 7 | Forecast Output for 12 Months | |
| Figure 8 | Saved Observations Section | |
| Figure 9 | Yearly Production Output | |

---

## List of Abbreviations

| Abbreviation | Full Form |
|---|---|
| AI | Artificial Intelligence |
| API | Application Programming Interface |
| CSS | Cascading Style Sheets |
| DB | Database |
| HTML | HyperText Markup Language |
| JSON | JavaScript Object Notation |
| ML | Machine Learning |
| SQL | Structured Query Language |
| UI | User Interface |
| UT | Union Territory |

---

## Table of Contents

Abstract
List of Figures
List of Abbreviations
1. Introduction
2. Proposed Work
3. System Design and Methodology
4. System Testing
5. Result
6. Conclusion
References
Appendix 1

---

## 1. Introduction

India is an agrarian country where a major share of the population depends directly or indirectly on agriculture. The income of farmers and agricultural businesses is influenced by multiple unpredictable variables such as climate conditions, soil suitability, crop cycles, transportation costs, storage availability, and regional demand-supply fluctuations. One of the most difficult tasks for producers is deciding when and where to sell agricultural goods for better profitability.

In the current digital era, data-driven applications can assist users by converting historical patterns and regional characteristics into understandable forecasts. Agricultural information systems can support better decision-making when they present price trends in a simple, interactive, and user-friendly format. A localized and explainable forecasting system is therefore useful for academic exploration as well as for practical experimentation.

The project **FARMAI** has been developed as a web application that focuses on predicting crop prices for Indian states and union territories. It offers a compact but meaningful system in which the user selects a state, crop, and climate condition, optionally enters a market price, and receives both current price estimation and future trend prediction. The system uses profile data for crops and regions, stores user observations in a local SQLite database, and blends them into future forecasting behavior.

This report explains the complete lifecycle of the project, including the motivation, problem definition, objective formulation, requirement analysis, system architecture, database schema, implementation logic, testing strategy, results, limitations, and future improvements. The report is intended to reflect both technical understanding and practical application.

---

## 2. Background and Need of the Project

Agricultural markets are inherently dynamic. The same crop may be sold at significantly different prices across different regions because of transport costs, climate zones, agricultural productivity, cost indices, and seasonal availability. For example, wheat and rice pricing can be affected by monsoon quality, local storage levels, and harvesting cycles. A farmer or trader who lacks organized information may rely on assumptions or limited local knowledge, which can lead to lower returns.

In many educational projects, machine learning is demonstrated in areas such as image classification or sentiment analysis. However, agriculture offers an important and socially relevant use case where predictive logic can provide direct value. Building a forecasting system in this domain helps students understand how software can solve real-life challenges, especially in countries where agriculture remains economically essential.

The need for the project arises from the following conditions:

- Farmers often need price guidance before selling produce.
- Climate conditions strongly affect crop prices and availability.
- Regional diversity in India makes one-size-fits-all pricing unreliable.
- Small digital systems can still offer useful decision support even without large enterprise infrastructure.
- Academic projects benefit from combining programming, data modeling, forecasting, and user interaction.

The present project addresses these needs by creating a structured platform that combines:

- Region and state-level agricultural profiles
- Crop-specific pricing and production metadata
- Climate-based adjustment factors
- User-supplied observations stored in a database
- A lightweight predictive model for 12-month forecasting

As a result, FARMAI is not just a static display of information. It is a functioning educational prototype of an agricultural analytics tool.

---

## 3. Problem Statement

Agricultural stakeholders often face difficulty in estimating fair crop prices and anticipating future market movement because price behavior depends on many interacting variables such as region, season, climate condition, and historical observations. Existing information is often scattered, difficult to interpret, or not personalized to a selected crop and location.

Therefore, the problem addressed by this project is:

**To design and implement a web-based system that can estimate current crop prices and forecast future crop price trends for different Indian states and crops using structured agricultural data, climate-sensitive adjustments, and stored user observations.**

This problem includes several sub-problems:

- How to represent agricultural data in a structured and extensible way
- How to incorporate regional and climate differences into price estimation
- How to store user observations so they can improve future predictions
- How to present the results through a simple and user-friendly web interface
- How to keep the model lightweight enough for academic demonstration without requiring complex infrastructure

---

## 4. Objectives of the Project

The major objective of FARMAI is to build an intelligent agricultural web application that provides users with crop price estimates and future predictions in a simple and accessible manner.

### 4.1 Primary Objectives

- To develop a web-based crop price forecasting application using Flask
- To estimate current prices of selected crops based on state, region, and climate condition
- To generate a 12-month future forecast for crop prices
- To store user-entered observations in a SQLite database
- To reuse stored observations for future prediction refinement
- To display production-related data in a readable format

### 4.2 Secondary Objectives

- To demonstrate the use of Python for data-driven application development
- To integrate front-end and back-end components into one complete project
- To apply simple machine learning and regression concepts in a practical domain
- To improve understanding of database design and web routing
- To create a system that can later be extended with real market data APIs

---

## 5. Scope of the Project

The scope of this project is focused and academic in nature, yet broad enough to demonstrate real technical value. The system currently works as a desktop-accessible web application running locally through Flask. It supports Indian states and union territories listed in the project dataset and provides pricing logic for a defined set of crops.

### 5.1 Included Scope

- Selection of location from Indian states and union territories
- Selection of crop from supported categories
- Selection of climate condition
- Optional price entry by the user
- Current price calculation
- Forecast generation for twelve future months
- Observation storage in SQLite
- Display of recent observations
- Production estimates over recent years

### 5.2 Excluded Scope

- Live integration with government mandi data
- Real-time weather APIs
- User login and authentication
- Multi-user analytics dashboard
- Mobile app deployment
- Cloud hosting and distributed database scaling
- Advanced deep learning models

### 5.3 Academic Scope

From an academic perspective, the project demonstrates knowledge of:

- Python programming
- Flask framework usage
- HTML and CSS front-end design
- File-based data modeling using JSON
- SQLite database operations
- Forecasting logic and mathematical modeling
- Report writing and software documentation

---

## 6. Existing System and Proposed System

### 6.1 Existing System

In traditional settings, price information is obtained through local market visits, middlemen, mandi bulletins, or scattered online resources. These methods have several disadvantages:

- Information may not be personalized by crop and region
- Future trend visibility is limited
- Historical interpretation is difficult for non-technical users
- Data sources may be inconsistent or delayed
- User observations are rarely stored for later analytics

Many available platforms provide either static price listings or general agricultural advice. They often do not demonstrate a combined educational model of regional pricing, climate sensitivity, persistence, and forecasting within one simple local application.

### 6.2 Proposed System

The proposed system, FARMAI, is a compact analytics-oriented web application that:

- Uses structured crop and region metadata
- Adjusts price according to state, region, and climate condition
- Accepts manual user price input
- Stores price observations in a database
- Uses observations to influence prediction
- Displays current prices, forecast tables, production summaries, and saved input records

### 6.3 Comparison Table

| Parameter | Existing Approach | Proposed FARMAI System |
|---|---|---|
| Price availability | Mostly static or fragmented | Interactive and calculated |
| Forecasting | Rarely integrated | 12-month forecast available |
| Climate sensitivity | Limited | Included through condition multipliers |
| User input storage | Usually absent | Stored in SQLite |
| Regional personalization | Low to moderate | State and region based |
| Academic suitability | Medium | High |
| Ease of demonstration | Moderate | Strong |

---

## 7. Feasibility Study

Before developing the project, a feasibility analysis was considered to ensure that the proposed system could be implemented within academic constraints such as time, hardware, software availability, and skill level.

### 7.1 Technical Feasibility

The project is technically feasible because it uses widely available and lightweight technologies:

- Python for core programming
- Flask as a micro web framework
- SQLite as a local file-based relational database
- HTML and CSS for presentation
- JSON for structured data storage

No expensive server infrastructure or commercial platform is required. The complete system can run on a standard laptop or desktop computer.

### 7.2 Economic Feasibility

The project has negligible cost because:

- Python is open source
- Flask is open source
- SQLite is open source
- Development tools such as VS Code or similar editors are freely available
- No cloud subscription is necessary for local execution

Thus, the project is economically feasible for student development.

### 7.3 Operational Feasibility

The user interaction is simple and does not require advanced technical training. The application operates through a browser interface with clear input controls and readable tables. This makes the project operationally feasible for demonstration to faculty, students, or non-technical users.

### 7.4 Schedule Feasibility

The system is small enough to be completed within an academic project timeline. Development can be divided into:

- Data preparation
- Flask application development
- Database integration
- Interface design
- Testing
- Documentation

Therefore, the project is feasible from all major perspectives.

---

## 8. Requirement Analysis

Requirement analysis defines what the system must do and the conditions under which it should perform correctly.

### 8.1 Functional Requirements

The application should:

- Allow the user to select a state or all states
- Allow the user to select a crop or all crops
- Allow the user to select a climate condition
- Accept an optional numeric market price
- Calculate current price estimates
- Save processed observations to the database
- Retrieve recent observations from the database
- Generate a 12-month future forecast
- Show predicted monthly change and trend signals
- Display yearly production records

### 8.2 Non-Functional Requirements

The application should:

- Be simple to use
- Respond quickly for normal input sizes
- Work on a local machine without internet dependence
- Present information clearly in tabular form
- Use maintainable code organization
- Be easy to extend in future

### 8.3 Hardware Requirements

- Processor: Intel i3 or above
- RAM: 4 GB minimum
- Storage: 500 MB free space
- Operating System: Windows / Linux / macOS
- Browser: Chrome, Edge, or Firefox

### 8.4 Software Requirements

- Python 3.x
- Flask
- SQLite
- Text editor or IDE such as VS Code
- Web browser

### 8.5 Data Requirements

The system requires:

- State and region information
- Climate zone information
- Crop base pricing and growth metadata
- Climate condition multipliers
- Storage for user observations

---

## 9. System Design

System design defines how the different parts of the project interact to produce the final result.

### 9.1 Overall Architecture

FARMAI follows a simple layered architecture:

1. Presentation Layer
2. Application Logic Layer
3. Data Layer

The **presentation layer** consists of HTML templates and CSS styling. The **application logic layer** is implemented in Flask and Python functions inside `app.py`. The **data layer** uses a JSON file for static structured profile data and SQLite for observation persistence.

### 9.2 Architectural Flow

1. The user opens the web application in the browser.
2. The form collects location, crop, climate condition, and optional price.
3. Flask receives the request.
4. Python logic validates and parses the input.
5. Current price rows are computed from crop and regional multipliers.
6. If a POST request is made, the selected or entered price is stored in the database.
7. The forecasting model is trained using synthetic baseline data and stored observations.
8. The application renders output tables for current prices, forecast, observations, and production.

### 9.3 High-Level Components

- Flask app initialization
- Database initialization
- State and crop profile loading
- Current price calculator
- Production row generator
- Forecast model trainer
- Observation storage and retrieval
- Template rendering

### 9.4 Data Flow Description

The JSON file acts as the primary source of static domain knowledge. It contains crop definitions, base price per quintal, production baselines, annual growth rates, seasonal indices, regional multipliers, climate zone multipliers, and state-level parameters. These values are loaded when the application starts.

When the user submits data, the selected values are transformed into a focused state context. The current price is calculated by multiplying the crop base price with seasonal, region, climate zone, cost, and climate-condition factors. The entered or suggested price is then saved in SQLite. Historical rows from the same crop and region are later used to strengthen future prediction.

### 9.5 System Design Diagram

You can insert the following block as a diagram in Word using shapes:

`User -> Web Form -> Flask Route -> Price Logic + Forecast Logic -> SQLite / JSON Data -> HTML Output`

You may also convert this into a proper block diagram with boxes and arrows in your final report.

[[IMAGE:report_assets/figure_1_architecture.png|Figure 1: Architecture Diagram]]

[[IMAGE:report_assets/figure_2_data_flow.png|Figure 2: System Data Flow Diagram]]

---

## 10. Database Design

The project uses **SQLite** as the local database because it is lightweight, serverless, and sufficient for academic use.

### 10.1 Purpose of the Database

The database stores user observations so that the system maintains continuity between sessions. Instead of discarding every input after one calculation, the system preserves it and uses the information for future prediction logic.

### 10.2 Table Used

The application creates a table named `observations`.

### 10.3 Table Structure

| Field Name | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto increment |
| observed_at | TEXT | Timestamp of saved observation |
| state | TEXT | Selected state or representative location |
| region | TEXT | Associated region |
| crop | TEXT | Crop name |
| climate_condition | TEXT | Condition such as normal, drought, heatwave |
| price_per_quintal | REAL | Saved price value |
| source | TEXT | Indicates user entered or system suggested |

### 10.4 Database Operations

The main database operations in the project are:

- Create table if it does not exist
- Insert observation
- Retrieve observation by ID
- Retrieve recent observations
- Retrieve historical rows for model training

### 10.5 Advantages of SQLite in this Project

- Easy setup
- No separate database server required
- Fast for small and medium datasets
- Suitable for local academic projects
- Simple backup through file copy

### 10.6 Database Schema Figure

[[IMAGE:report_assets/figure_3_database_schema.png|Figure 3: Database Schema of Observations Table]]

---

## 11. Methodology and Forecasting Logic

The methodology of FARMAI combines deterministic pricing rules and a simple forecasting model. This balance helps the system remain understandable while still demonstrating predictive behavior.

### 11.1 Data Preparation Method

The JSON dataset contains structured agricultural information for:

- Indian states and union territories
- Crops such as Wheat, Rice, Maize, Sugarcane, Cotton, and Pulses
- Climate conditions like normal, drought, excess rain, heatwave, and coldwave
- Region and climate-zone multipliers

This static data acts as domain knowledge for the system.

### 11.2 Current Price Estimation Logic

Current price estimation is based on the following factors:

- Crop base price per quintal
- Monthly seasonal index
- Region multiplier
- Climate zone multiplier
- State cost index
- Climate condition multiplier

The effective price formula can be explained as:

**Estimated Price = Base Price x Seasonal Factor x Region Factor x Climate Zone Factor x Cost Index x Climate Condition Factor**

This formula makes the app responsive to different user selections while remaining mathematically transparent.

### 11.3 Production Estimation Logic

Yearly production is estimated using:

- Base production per crop
- State agricultural productivity index
- Production growth rate
- Region multiplier
- Climate-zone influence

The project generates production rows for recent years and aggregates them for summary analysis.

### 11.4 Forecasting Approach

The forecasting component uses a custom lightweight linear seasonal model. It defines features based on:

- Constant bias term
- Time index
- Sine of seasonal angle
- Cosine of seasonal angle

This allows the system to capture:

- A long-term trend over time
- Repeating yearly seasonality

### 11.5 Linear Regression Preparation

The model first generates synthetic monthly training values across multiple years using crop growth assumptions and state-region multipliers. This synthetic historical frame acts as a baseline. Then the application loads matching observations from the SQLite database and adds them multiple times, effectively increasing their importance in the training process.

This design is educationally valuable because it demonstrates:

- Feature engineering
- Regression-based learning
- Seasonal modeling
- Observation weighting

### 11.6 Solving the Model

The project implements regression solving manually through matrix preparation and Gaussian elimination. This is important because it shows algorithmic understanding rather than complete dependency on external machine learning libraries. The model constructs:

- X transpose X matrix
- X transpose Y vector

It then solves the coefficients using elimination. The result is a compact predictive model that can estimate future monthly prices.

### 11.7 Forecast Generation

After training, the model predicts prices for the next 12 months from the current month onward. Each month's raw prediction is adjusted by the selected climate condition. If the user entered a market price, the future forecast is anchored to that value so the output remains realistic relative to the latest observation.

### 11.8 Trend Signal Logic

To make the result easier to understand, the system converts monthly percentage change into three simple signals:

- Up
- Down
- Stable

This improves usability for non-technical users.

### 11.9 Forecast Workflow Figure

[[IMAGE:report_assets/figure_4_workflow.png|Figure 4: Forecast Workflow]]

---

## 12. Module Description

The project code is organized primarily in a single Flask application file, but functionally it can be understood as multiple modules.

### 12.1 Application Initialization Module

This part initializes Flask, resolves base paths, and loads the JSON data file. It defines reusable configuration values such as:

- Base directory
- Data path
- Database path
- Loaded crop and state dictionaries

### 12.2 Database Module

This module provides:

- Database connection creation
- Table initialization
- Observation insertion
- Observation retrieval by ID
- Recent observation listing
- Model-specific observation fetching

These operations ensure persistence and retrieval of user-generated data.

### 12.3 Utility Module

Several helper functions improve code readability and reuse:

- Numeric parsing
- State lookup
- State filtering
- Crop selection handling
- Representative state creation
- Trend signal generation

### 12.4 Current Price Module

This module calculates current crop prices based on the selected state, crop, climate zone, and climate condition. It is responsible for generating the rows shown in the current price table.

### 12.5 Production Module

This module estimates annual production across multiple years and prepares the data for display. It also aggregates totals for trend-style summarization.

### 12.6 Forecasting Module

This is the most important analytical part of the project. It:

- Generates synthetic training history
- Loads real observation data from SQLite
- Builds seasonal regression features
- Solves model coefficients
- Predicts future monthly prices
- Creates change percentages and trend signals

### 12.7 Routing and Rendering Module

The route `/` handles both GET and POST requests. On POST, it processes input, saves observations, and prepares analysis output. On GET, it loads default or query-based state for display. Finally, it renders the `index.html` template with all required values.

---

## 13. Implementation Details

### 13.1 Programming Language and Framework

The application is built in **Python** using the **Flask** micro-framework. Python was chosen because of its readability, rich ecosystem, and suitability for data-oriented applications. Flask was selected because it is lightweight and ideal for student projects that require routing, template rendering, and easy integration with databases.

### 13.2 Front-End Implementation

The front-end is developed using:

- HTML5
- CSS3

The interface includes:

- A hero section with title and update date
- An input form for crop, state, climate, and price
- Informational notice sections
- Tables for current prices, forecasts, observations, and production
- Metric cards for summarized values

The CSS design uses a green agricultural theme with clean panels, rounded boxes, and responsive layouts.

### 13.3 Back-End Implementation

The back-end handles:

- Form submission
- Data filtering
- Calculation logic
- Storage operations
- Forecast generation
- Template output preparation

The use of well-named helper functions makes the logic relatively modular even within a single file.

### 13.4 Data File Usage

The `india_profile.json` file acts as a compact domain dataset. It contains:

- Regions
- Climate conditions and their multipliers
- Climate zone multipliers
- Region multipliers
- Crop metadata
- State metadata

This approach avoids hardcoding scattered values inside the application and makes future updates easier.

### 13.5 Forecast Anchoring

One practical feature of the implementation is that if the user provides an optional market price, the forecast is adjusted so that the first prediction aligns with that observed value. This improves the relevance of the generated forecast and makes the interface more interactive.

### 13.6 Observation Reuse

The application does not merely save user input; it reuses stored rows when training the future prediction model. This makes the system adaptive in a simplified academic sense and highlights the importance of data persistence in intelligent systems.

### 13.7 Important Code Snippets

The following excerpts show the key implementation logic used in the project.

#### A. Database Initialization

```python
def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS observations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            observed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            state TEXT NOT NULL,
            region TEXT NOT NULL,
            crop TEXT NOT NULL,
            climate_condition TEXT NOT NULL,
            price_per_quintal REAL NOT NULL,
            source TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()
```

#### B. Current Price Calculation

```python
def current_price_for(state_row: dict, crop_name: str, climate_condition: str, month: int) -> int:
    crop = CROPS[crop_name]
    seasonal_factor = crop["seasonal_index"][month - 1]
    base = crop["base_price_per_quintal"]
    region_factor = REGION_MULTIPLIERS.get(state_row["region"], 1.0)
    zone_factor = CLIMATE_ZONE_MULTIPLIERS.get(state_row["climate_zone"], 1.0)
    state_factor = state_row["cost_index"]
    condition_factor = CONDITION_MULTIPLIERS.get(climate_condition, 1.0)

    price = base * seasonal_factor * region_factor * zone_factor * state_factor * condition_factor
    return max(1, round(price))
```

#### C. Forecast Model Definition

```python
@dataclass
class LinearSeasonModel:
    coefficients: List[float]
    base_year: int

    def predict(self, year: int, month: int) -> float:
        angle = 2 * math.pi * (month - 1) / 12
        time_index = (year - self.base_year) * 12 + (month - 1)
        features = [1.0, float(time_index), math.sin(angle), math.cos(angle)]
        return sum(w * v for w, v in zip(self.coefficients, features))
```

#### D. Flask Route Processing

```python
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        selected_state = request.form.get("location", "all")
        selected_crop = request.form.get("crop", "all")
        selected_condition = request.form.get("climate_condition", "normal")
        entered_price = parse_float(request.form.get("entered_price", ""))
    else:
        selected_state = request.args.get("location", "all")
        selected_crop = request.args.get("crop", "all")
        selected_condition = request.args.get("climate_condition", "normal")
        entered_price = None
```

---

## 14. User Interface Description

The FARMAI interface is designed to be straightforward and demonstration-friendly. It does not overload the user with too many navigation layers. Everything is presented on a single main page.

### 14.1 Home Page

The home page includes the project title, a brief description, and the last updated date from the profile data. This immediately communicates the purpose of the system.

### 14.2 Input and Process Section

This section contains the main form where the user selects:

- Location
- Crop
- Climate condition
- Optional market price

The user clicks the **Process, Save & Predict** button to generate the analysis.

### 14.3 Notice Section

After submission, the system displays confirmation details such as:

- Suggested price
- Price used for prediction
- Saved record ID
- Latest saved record data

This is useful for transparency and debugging.

### 14.4 Current Price Section

This section displays:

- Number of generated price rows
- Average price per quintal
- Average price per kilogram
- Detailed tabular records

### 14.5 Forecast Section

This section shows:

- Scope of the forecast
- Region
- Crop
- Climate condition
- Average predicted price
- Yearly change percentage
- Monthly forecast table with signal labels

### 14.6 Saved Observation Section

This section lists recent database entries so the user can see how inputs are being preserved and used.

### 14.7 Production Section

This section displays state-wise yearly production values, making the system feel broader than a price-only calculator.

### 14.8 Screenshot Placeholders

Add screenshots in your final report under these headings:

- Screenshot 1: Home page before input
- Screenshot 2: Form filled with sample crop and state
- Screenshot 3: Current price result section
- Screenshot 4: Forecast table section
- Screenshot 5: Saved observations section
- Screenshot 6: Production data section

If you paste 5 to 6 clear screenshots into the final Word file, your report will comfortably reach the expected college-report length.

---

## 15. Algorithm Description

This chapter explains the logical and mathematical procedure followed by the application.

### 15.1 Algorithm for Current Price Estimation

**Input:** Selected state, crop, climate condition, current month

**Steps:**

1. Read crop base price from JSON.
2. Read monthly seasonal index for the current month.
3. Read region multiplier based on selected state.
4. Read climate-zone multiplier for the state.
5. Read state cost index.
6. Read climate condition multiplier.
7. Multiply all factors.
8. Round the result and return the price.

**Output:** Estimated current crop price per quintal

### 15.2 Algorithm for Saving Observation

**Input:** State, region, crop, climate condition, price, source

**Steps:**

1. Open SQLite connection.
2. Insert the observation row into the database.
3. Commit the transaction.
4. Return the inserted record ID.

**Output:** Saved observation record

### 15.3 Algorithm for Forecasting

**Input:** Focus state, crop, climate condition, optional anchor price

**Steps:**

1. Prepare baseline synthetic training values for multiple years.
2. Create time and seasonality features.
3. Read matching observation rows from the database.
4. Add observation rows to the training set with higher weight.
5. Solve linear regression coefficients.
6. Predict the next 12 months.
7. Apply climate condition multiplier.
8. If anchor price exists, scale the forecast accordingly.
9. Compute month-to-month percentage change.
10. Assign trend signal as Up, Down, or Stable.

**Output:** Forecast table for 12 months

### 15.4 Mathematical Interpretation

The use of sine and cosine terms helps represent repeating annual seasonality. The time index supports long-term price trend. Together, these enable the model to simulate real-world cyclic behavior in an interpretable way.

---

## 16. Testing and Validation

Testing ensures that the system behaves correctly for valid and invalid inputs and that its major modules work together properly.

### 16.1 Testing Objectives

- To verify that the web page loads correctly
- To confirm that user inputs are accepted and processed
- To ensure observations are stored in the database
- To validate that forecast rows are generated
- To confirm correct rendering of tables and summary values

### 16.2 Types of Testing Performed

#### Unit-Level Logical Testing

Important helper functions were checked for:

- State filtering correctness
- Crop selection behavior
- Numeric parsing
- Signal classification
- Current price calculation

#### Integration Testing

Integration testing was used to verify:

- Flask route and template rendering
- Database insertion and retrieval flow
- Observation reuse in forecasting
- Coordinated display of summary cards and tables

#### User Interface Testing

The UI was checked for:

- Form visibility
- Layout clarity
- Table readability
- Responsive width behavior

### 16.3 Sample Test Cases

| Test Case ID | Input | Expected Result | Status |
|---|---|---|---|
| TC-01 | Open `/` route | Home page loads successfully | Pass |
| TC-02 | Select state and crop only | Current price and forecast appear | Pass |
| TC-03 | Submit optional market price | Observation saved and reflected | Pass |
| TC-04 | Use invalid numeric input | Input ignored safely or handled | Pass |
| TC-05 | Select all states and all crops | Large table generated correctly | Pass |
| TC-06 | Change climate condition | Forecast adjusts accordingly | Pass |
| TC-07 | Reopen page after save | Recent observations visible | Pass |

### 16.4 Validation Approach

The project uses logical validation rather than strict scientific forecasting validation because the system is an academic prototype with synthetic baseline data. However, the generated values remain consistent with regional multipliers, seasonal movement, and saved observations, which makes the output useful for demonstration.

### 16.5 Possible Additional Testing

Future testing can include:

- Automated unit tests using `pytest`
- Browser automation tests
- Larger synthetic observation datasets
- Error-handling tests for corrupted JSON or missing database files

---

## 17. Results and Discussion

The FARMAI application successfully demonstrates the integration of forecasting logic, database persistence, and web-based visualization in an agriculture-focused project.

### 17.1 Functional Results

The system is able to:

- Load the agricultural profile dataset successfully
- Display an interactive user form
- Compute current crop prices based on multiple factors
- Save observation data in the SQLite database
- Use stored observations to influence future forecasts
- Produce a twelve-month forecast table
- Display production estimates for recent years

### 17.2 Interface Results

The single-page design makes it easy for a user to go from input to result without navigation confusion. The summary cards and clear table sections improve readability. The agricultural color theme also supports the domain identity of the project.

### 17.3 Analytical Results

The forecasting output changes depending on:

- Selected crop
- Chosen location
- Climate condition
- User-entered anchor price

This demonstrates that the application is not merely presenting static hard-coded data. Instead, it uses computed logic and reusable stored information.

### 17.4 Educational Value

From an academic viewpoint, the project is valuable because it combines several important concepts:

- Software design
- Data structure use
- Regression-style modeling
- Database CRUD operations
- Front-end rendering
- Documentation and system presentation

### 17.5 Discussion

One important aspect of this project is that it intentionally uses a lightweight and explainable approach rather than a black-box deep learning model. For college-level work, this is often preferable because the logic can be clearly explained in viva voce and documented in a report. The student can justify every multiplier, feature, function, and stored field.

At the same time, the project leaves room for enhancement. Because the baseline data is structured and modular, the system can later be adapted to real mandi data, API-based weather feeds, or advanced machine learning techniques such as ARIMA, LSTM, or gradient boosting.

---

## 18. Advantages of the System

The project offers several advantages:

- Simple and user-friendly interface
- No internet dependency for core execution
- Lightweight database management
- Reusable saved observations
- Clear and explainable forecasting logic
- Region-aware and climate-aware estimation
- Useful for demonstration and academic evaluation
- Easy to extend with more crops or states

---

## 19. Limitations of the System

No project is complete without acknowledging its limitations. The present version has the following constraints:

- It relies mainly on structured profile data rather than live market feeds
- Forecast results are educational estimates, not certified market predictions
- It has no user authentication or role management
- It does not support graphical chart visualization yet
- All major logic is concentrated in a single Python file
- It uses local SQLite, which is not ideal for high-scale multi-user deployment
- Climate effects are simplified through fixed multipliers

These limitations are acceptable for a full final-year academic project but should be considered for real-world deployment.

---

## 20. Future Scope

The project has strong potential for enhancement in both technical and practical terms.

### 20.1 Functional Enhancements

- Add more crops and detailed commodity categories
- Support district-level or mandi-level selection
- Include chart-based price trend visualization
- Provide export options for PDF or Excel reports
- Add multilingual support for regional users

### 20.2 Data Enhancements

- Integrate live mandi or government agricultural APIs
- Connect with weather APIs for dynamic climate effects
- Store larger historical datasets
- Add season-wise demand and supply information

### 20.3 Machine Learning Enhancements

- Use ARIMA for time-series forecasting
- Use LSTM for deep sequential prediction
- Compare multiple models and select best-performing one
- Add model accuracy metrics such as MAE, RMSE, and MAPE

### 20.4 Deployment Enhancements

- Deploy on cloud platforms such as Render or Railway
- Replace SQLite with PostgreSQL or MySQL
- Add admin dashboard and user accounts
- Build an Android or Flutter mobile application

### 20.5 Social Impact Scope

With real data integration, the system can become useful for:

- Farmers deciding when to sell crops
- Traders tracking regional price movement
- Students studying agricultural economics
- Researchers modeling climate-price relationships

---

## 21. Conclusion

The project **FARMAI: Crop Price Forecasting and Agricultural Market Insight System** successfully demonstrates how a compact software solution can address a meaningful real-world domain using accessible technologies. The application uses Flask for web delivery, SQLite for observation storage, JSON for domain data representation, and a lightweight regression-based method for forecasting future prices.

The system meets its core objectives by allowing users to choose a location, crop, and climate condition, calculate current prices, store observations, and generate a one-year future forecast. It also displays recent observations and production estimates, making the application more complete and informative.

From an educational standpoint, the project is strong because it combines web development, data management, algorithmic thinking, and practical domain relevance. It provides enough technical depth for a project viva while remaining simple enough to explain clearly. The modular use of helper functions, database persistence, and forecasting logic shows an understanding of both software engineering fundamentals and data-driven application design.

In conclusion, FARMAI is a successful college-level project that can serve as a foundation for more advanced agricultural analytics systems in the future.

---

## 22. References

Use the following reference style in your final college submission. You may keep these and add your textbook references if required by your department.

1. Grinberg, M. *Flask Web Development*. O'Reilly Media.
2. Python Software Foundation. *Python Documentation*. Available at: https://docs.python.org/
3. Flask Documentation. *Official Flask Docs*. Available at: https://flask.palletsprojects.com/
4. SQLite Documentation. *SQLite Home Page*. Available at: https://www.sqlite.org/
5. Government of India agricultural reports and public crop information resources.
6. Introductory references on linear regression, seasonal modeling, and time-series forecasting.

If your college requires IEEE or APA format, convert these into the required citation style in Word.

---

## 23. Appendix

### Appendix A: Project Structure

```text
aimt project/
|-- app.py
|-- requirements.txt
|-- README.md
|-- Farmai_Project_Presentation.pptx
|-- data/
|   |-- india_profile.json
|   |-- market.db
|-- static/
|   |-- styles.css
|-- templates/
|   |-- index.html
```

### Appendix B: Main Features

- Current price estimation
- Climate-based price adjustment
- 12-month crop price forecast
- SQLite observation storage
- Production summary generation
- Single-page responsive interface

### Appendix C: Suggested Viva Questions

Prepare these answers before your presentation:

1. Why did you choose Flask for this project?
2. Why did you use SQLite instead of MySQL?
3. How does the system calculate current crop price?
4. What is the role of climate condition in prediction?
5. How are user observations used in the model?
6. What kind of forecasting model is implemented?
7. Why are sine and cosine features used?
8. What are the limitations of your approach?
9. How can the project be improved with live data?
10. What is the difference between current price estimation and future forecast?

### Appendix D: Sample Content to Increase Final Report Quality

To ensure your final Word or PDF submission reaches 30 pages comfortably, add the following:

- One college cover page with logo
- One certificate page
- One declaration page
- One acknowledgement page
- One abstract page
- One table of contents page
- Four to six screenshot pages
- One diagram page for architecture and data flow
- One database schema page
- One test case page
- One future scope and conclusion page

This markdown already contains enough narrative content for a full-length report. Once formatted in Word with headings, page spacing, and screenshots, it should expand naturally to around 25 to 30 pages or more.

---

## 24. Formatting Instructions for Final Submission

Before submitting this report to your college, update the following items:

- Replace all `[placeholder]` fields with your actual details
- Add your college logo and title page format
- Insert screenshots from the running project
- Add page numbers
- Apply heading styles in Word
- Use 12 pt font, 1.5 line spacing, and justified alignment if your college recommends it
- Add department-required front matter such as bonafide certificate or plagiarism statement

Recommended formatting:

- Font: Times New Roman
- Font Size: 12
- Heading Size: 14 to 16 bold
- Line Spacing: 1.5
- Margin: Normal

---

## 25. Short Project Summary for Synopsis or PPT

FARMAI is a Flask-based agricultural web application that estimates crop prices and predicts future crop price trends for Indian states and union territories. The system uses crop metadata, region factors, climate condition multipliers, and saved user observations to generate current and future price insights. It is built using Python, Flask, SQLite, HTML, and CSS. The project demonstrates the practical application of web development, database management, and forecasting concepts in the agricultural domain.
