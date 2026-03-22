# insurance-rejection-assistant
Insurance Rejection Assistant to guide pharmacy staff through insurance overrides
# Insurance Rejection Assistant

A machine learning-powered web application designed to help pharmacy staff quickly interpret insurance rejection messages and determine the appropriate next steps.

This application analyzes pharmacy claim rejection text and classifies it into common categories such as:

- Prior Authorization Required
- Refill Too Soon
- NDC Issues
- DUR Rejects
- Not Covered
- Eligibility Issues

It then provides a suggested next step to help resolve the rejection efficiently.

---

Features:

- NLP-based classification using TF-IDF and Logistic Regression
- Real-time prediction through a Flask web app
- Pharmacy-specific logic based on real-world workflows
- Handles common rejection scenarios such as DUR, TAR, and NDC errors
- Clean and user-friendly interface



Stack used:

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML/CSS




How it works:

1. A dataset of rejection messages is used to train a classification model.
2. The model learns patterns using TF-IDF vectorization.
3. A Logistic Regression model predicts the rejection category.
4. The app maps each category to a recommended resolution step.

Future improvements:

- Add payer-specific logic (Medi-Cal, Medicare, Commercial)
- Implement user feedback loop for model improvement
- Integrate LLM for enhanced explanations

  This project is inspired by real pharmacy workflows and insurance claim processing challenges, including prior authorizations, formulary restrictions, and claim rejections. Built as part of a healthcare + data analytics learning project.
  <img width="3840" height="2040" alt="image" src="https://github.com/user-attachments/assets/ed98ecf0-420e-4fd2-8a49-8e2f2fac56c2" />


