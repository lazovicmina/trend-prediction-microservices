````markdown
# Trend Prediction Microservices (Machine Learning)

A microservices-based machine learning application for predicting Walmart sales trends using FastAPI, Docker, and Scikit-learn.

The project follows a microservices architecture, where data processing, machine learning, and API logic are separated into independent services. The API Gateway acts as a single entry point for client requests.

---

## Architecture

Client > **API Gateway (8000)** > **Trend Service (8001)** > **Data Service (8002)**

### Services

- **API Gateway**
  - Receives client requests
  - Routes requests to the appropriate microservice

- **Data Service**
  - Loads the Walmart dataset
  - Performs feature engineering
  - Returns processed data

- **Trend Service**
  - Trains machine learning models
  - Stores the active model
  - Generates predictions
  - Returns evaluation metrics

---

## Project Structure

```text
project/
│── api_gateway/
│── trend_service/
│── data_service/
│── dataset/
│── docker-compose.yml
│── README.md
```

---

## Dataset

The project uses the Walmart Sales dataset (`train.csv`) containing the following columns:

- `Store`
- `Dept`
- `Date`
- `Weekly_Sales`
- `IsHoliday`

---

## Technologies

- Python
- FastAPI
- Docker
- Docker Compose
- Pandas
- NumPy
- Scikit-learn

---

## Feature Engineering (Data Service)

The following features are extracted from the `Date` column:

- `month` - sales month
- `day_of_week` - day of the week
- `sales_last_7_days` - 7-day rolling average of sales (short-term trend)

---

## Machine Learning Models (Trend Service)

The project implements two regression models:

- **Linear Regression (`linear`)**
  - Baseline model used for comparison.

- **Random Forest Regressor (`rf`)**
  - More advanced ensemble model capable of capturing non-linear relationships.

---

## Model Evaluation

The trained models are evaluated using:

- **MAE (Mean Absolute Error)**
- **RMSE (Root Mean Squared Error)**

---

## Running the Project

### Prerequisites

Make sure Docker Desktop is installed.

### Build and Start

From the project's root directory run:

```bash
docker compose up --build
```

---

## Available Services

API Gateway: http://localhost:8000 |
Trend Service: http://localhost:8001 |
Data Service: http://localhost:8002 |

---

## Swagger Documentation

The REST APIs can be explored using Swagger UI:

- http://localhost:8000/docs
- http://localhost:8001/docs
- http://localhost:8002/docs

---

## Main API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/modeli/treniraj` | Train a machine learning model |
| GET | `/modeli/predikcija` | Generate sales predictions |
| GET | `/modeli/metrike` | Return model evaluation metrics |

---

## Example Request

Train the Random Forest model:

```http
POST http://localhost:8000/modeli/treniraj?model=rf
```

Example response:

```json
{
    "status": "Model trained successfully."
}
```

---

## Skills Demonstrated

- Microservices Architecture
- Machine Learning
- Feature Engineering
- REST API Development
- FastAPI
- Docker Containerization
- Model Training
- Model Evaluation
- Data Processing

---

## Future Improvements

- Add model versioning
- Deploy with Kubernetes
- Integrate a database
- Implement authentication
- Add CI/CD pipeline
- Improve prediction performance through hyperparameter tuning

---

## Author 

Mina Lazović
