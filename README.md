# 🌸 Iris Flower Classification Web App

My first Machine Learning web application, built to explore how a classification model can be trained and integrated into a working website.

This project uses the **K-Nearest Neighbors (KNN)** algorithm to predict the species of an Iris flower based on its physical measurements. I built the frontend using HTML and CSS and connected it to a Python Flask backend.

## 🚀 About the Project

The idea behind this project was simple: take a Machine Learning model beyond a Jupyter Notebook and make it usable through a web interface.

Users can enter four measurements of an Iris flower:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

Based on these measurements, the application predicts one of three Iris species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## 🛠️ Technologies Used

| Technology | How I used it |
|---|---|
| Python | Main programming language |
| NumPy | Distance calculations and KNN prediction |
| Scikit-learn | Training and evaluating the model in Google Colab |
| Flask | Connecting the model with the web application |
| HTML & CSS | Building and styling the user interface |
| Git & GitHub | Managing and publishing the project |

## 🧠 Understanding the Machine Learning Model

I used the **K-Nearest Neighbors (KNN)** algorithm for this classification task.

KNN predicts the species of a new flower by finding the most similar flowers in the training dataset and using majority voting among its nearest neighbors.

### Model Details

- Algorithm: K-Nearest Neighbors
- Number of Neighbors (K): 3
- Training Samples: 120
- Testing Samples: 30
- Test Accuracy: **100%**

The model achieved 100% accuracy on this particular test split of 30 samples.

## ⚙️ How the Application Works

Here's what happens when someone uses the application:

1. The user enters the flower's four measurements.
2. Flask receives the input from the website.
3. NumPy calculates the distance between the input and the training samples.
4. The application finds the 3 nearest neighbors.
5. Majority voting determines the predicted flower species.
6. The result is displayed on the website.

## 📂 Project Structure

```text
Iris/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── iris_data.npz
├── Iris.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Run the Project Locally

Want to try the application on your computer? Follow these steps.

### 1. Clone the repository

```bash
git clone https://github.com/supreettekawade-coder/iris-flower-classifier.git
```

### 2. Open the project folder

```bash
cd iris-flower-classifier
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Start the application

```bash
python app.py
```

### 7. Open the application

Visit this address in your browser:

`http://127.0.0.1:5000`

## 🎯 What I Learned

While building this project, I got hands-on experience with:

- Understanding how a classification algorithm like KNN works.
- Training and evaluating a Machine Learning model.
- Using NumPy for numerical calculations.
- Connecting a Machine Learning workflow with a Flask application.
- Building a simple frontend using HTML and CSS.
- Using Git and GitHub to manage and publish a project.

This project helped me understand how Machine Learning can move from experimentation in a notebook to a usable web application.

## 👨‍💻 About Me

I'm **Supreet Tekawade**, an Electronics and Telecommunication Engineering student exploring Python, Machine Learning, and web development.

This is one of my steps toward learning how to build practical applications using technology.

- GitHub: [supreettekawade-coder](https://github.com/supreettekawade-coder)

---

⭐ Thanks for checking out my project! Feel free to explore the code and share your feedback.