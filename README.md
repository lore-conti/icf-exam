# ICF Exam Preparation Quiz App

A simple web-based quiz application using Python and Flask to help preparation for ICF Exam. This app displays multiple-choice questions, provides feedback, and shows the final score.

## Features
- Multiple-choice questions in random order, with answer options shuffled on each question
- Feedback and explanation after each answer
- Running score, final score, and restart
- Optional shared password; no database, quiz progress is kept in the signed session cookie

## Questions source
267 questions, written with AI help and reviewed against the ICF documents that the ACC Exam tests (as of December 2026):

| Document | Version |
|---|---|
| ICF Code of Ethics, with interpretive statements, Ethics FAQs and case studies | 2020, rev. 06.25.21 |
| ICF Core Competencies | 2019 |
| ICF Core Values | rev. 01.26.22 |
| Referring a Client to Therapy | ICF, 2018 |

The 2025 Code of Ethics and 2025 Core Competencies are not covered. Each explanation ends with its source, and every page of the app shows this list. See [REVIEW.md](REVIEW.md) for what the December 2026 review changed.

## Run locally
```
git clone https://github.com/lore-conti/icf-exam.git
cd icf-exam
python -m venv venv
source venv/bin/activate        # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. On Windows, `set_env_variables.bat` sets development values.

## Configuration
| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Signs the session cookie. Must be fixed in production, or sessions reset on every restart. |
| `APP_PASSWORD` | Shared password for the quiz. If unset, the quiz is open to anyone. |
| `FLASK_DEBUG` | Set to `1` for debug mode when running `python app.py`. |

## Deploy on Render
`render.yaml` defines a single free web service (`gunicorn app:app`). Create it as a Blueprint, or on an existing service set the start command to `gunicorn app:app` and add `SECRET_KEY` and `APP_PASSWORD` as environment variables. No database is needed.

## File overview
* `app.py`: routes and quiz logic
* `quiz_data.py`: questions, options, correct answers and explanations
* `templates/`: `login.html`, `quiz.html`, `result.html`, `finish.html`
* `static/styles.css`: styles
* `render.yaml`: Render deployment

## Adding new questions
Add a dictionary to the `quiz` list in `quiz_data.py`. Options are shuffled at runtime, so the letter of the correct answer in the file does not matter.
```python
{
    "question": "Sample question?",
    "options": {
        "A": "Option 1",
        "B": "Option 2",
        "C": "Option 3",
        "D": "Option 4"
    },
    "answer": "B",
    "explanation": "Explanation for the correct answer."
}
```

## Disclaimer
This mock exam and associated materials are created solely for the author training and educational purposes. This is NOT an official International Coaching Federation (ICF) product or examination. The content provided is based on publicly available information about the ICF ACC credentialing process and should not be considered as a substitute for official ICF study materials, training, or examination preparation resources. 

While every effort has been made to ensure accuracy and alignment with ICF standards, this material:
- Is not endorsed by, affiliated with, or approved by the International Coaching Federation (ICF)
- Has been generated using artificial intelligence to create the exam questions
- Should not be considered a guarantee of success on the actual ICF ACC credentialing exam
- May not reflect the most current ICF standards, competencies, or examination format
- Is to be used at the user's own risk and discretion

Users are strongly encouraged to:
- Refer to official ICF resources and materials 
- Participate in ICF-accredited training programs
- Consult the ICF website for the most up-to-date information
- Verify all information independently

The creator and distributor of this material assume no responsibility or liability for any errors or omissions in the content or for the results obtained from the use of this information.



## License
This project is licensed under the MIT License.