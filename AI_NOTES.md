# AI Usage Notes

## 1. Which parts of the code were AI-generated vs. written by me

I used AI (ChatGPT) extensively to assist with the development of this assignment. AI generated the initial project structure, Flask route implementations, JSON storage logic, utility functions, and the initial unit tests based on my prompts.

My contributions included:

* Designing and refining the API endpoints.
* Choosing the project structure and file organization.
* Reviewing and understanding all AI-generated code before integrating it.
* Testing every endpoint and verifying the application's behavior.
* Improving the API design, validation logic, and overall implementation where necessary.
* Writing the final documentation and ensuring the project met the assignment requirements.

## 2. What I validated, tested, or changed in the AI's output, and why

I carefully reviewed every piece of AI-generated code instead of using it directly.

Some of the improvements I made include:

* **Improved the API design:** The initial suggestion used a separate route for filtering expenses by category. I changed this to use a query parameter (`GET /expenses?category=Food`), which is a more RESTful approach and avoids creating unnecessary endpoints.

* **Added validation for negative amounts:** The initial implementation allowed negative expense amounts. I added validation to reject negative values and return an appropriate error response, covering an important edge case.

* **Verified functionality:** I tested each endpoint to ensure expense creation, retrieval, filtering, total calculations, and deletion behaved as expected and produced the correct HTTP responses.

## 3. AI suggestions I decided not to use, and why

I chose not to use some of AI's suggestions because they did not align with the assignment requirements or the intended scope.

* **SQLite database:** AI suggested using SQLite for data storage. I decided against this because the assignment explicitly stated that storing data in a local JSON file was sufficient, and adding a database would introduce unnecessary complexity.

* **FastAPI instead of Flask:** AI recommended implementing the project using FastAPI. I chose Flask because this is a relatively small REST API, and Flask provides a simpler, lightweight solution while fully satisfying the assignment requirements.

* **Separate calculation endpoints:** AI suggested creating separate endpoints such as `/expenses/total` and `/expenses/total/<category>` for expense summaries.
  * *Why I didn't use it*: I consolidated this into a single queryable endpoint (`GET /expenses/totals?category=xxx`) that handles both overall totals and category-specific totals cleanly depending on the query parameter presence. This reduced endpoint sprawl and followed query parameter standards for subset queries.
