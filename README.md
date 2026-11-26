# Mini Smart Data Analyzer

**Assignment 3 - 15 Marks**

A Python command-line program that accepts at least 10 numerical values, analyzes them with NumPy, and requests a short explanation from Groq AI.

## Features

- Accepts 10 or more numbers separated by spaces or commas
- Validates that all entered values are numeric
- Stores values in a Python list and converts them to a NumPy array
- Calculates mean, median, maximum, minimum, and sum
- Displays values in ascending order
- Finds values greater than the mean
- Uses separate functions to organize the program
- Sends calculated statistics to Groq for a simple-English insight
- Reads the API key from `.env`; the key is not stored in the Python code

## Project files

```text
mini_smart_data_analyzer/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- Internet connection for the Groq AI insight
- A Groq API key

## Setup on Windows (VS Code / PowerShell)

1. Extract the ZIP file.
2. Open the extracted `mini_smart_data_analyzer` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this command in the same terminal and activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

6. Install the required packages:

   ```powershell
   pip install -r requirements.txt
   ```

7. Create your private environment file. In PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

8. Open `.env` and replace `your_groq_api_key_here` with your own Groq API key. Do not share this key.
9. Run the program:

   ```powershell
   python main.py
   ```

10. Enter at least 10 numbers, for example:

    ```text
    10 20 30 40 50 60 70 80 90 100
    ```

## Groq API key

Create or copy your key from the Groq Console: https://console.groq.com/keys

The project uses the Groq Python SDK and the `openai/gpt-oss-20b` model. Model availability and account limits can change. If Groq cannot return an answer, the program still displays the NumPy analysis and prints an error message.

## Important security note

- Never upload `.env` to GitHub.
- `.gitignore` already excludes `.env` and virtual-environment folders.
- Upload `.env.example` only; it contains a placeholder, not a real key.
- If a real key is accidentally pushed, revoke it in the Groq Console and create a new one.

## GitHub submission

Create a **public** repository on GitHub, for example `mini-smart-data-analyzer`.

From the project folder, run:

```powershell
git init
git add .
git status
```

Check the file list carefully. Make sure `.env` is NOT listed. Then run:

```powershell
git commit -m "Complete Assignment 3 Mini Smart Data Analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/mini-smart-data-analyzer.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If `origin` already exists, use `git remote set-url origin https://github.com/YOUR-USERNAME/mini-smart-data-analyzer.git` instead of adding it again.

Copy your public repository URL and submit it to your teacher.

## Screenshot requirement

After running the program successfully in your terminal:

1. Make sure the output shows entered data, all five statistics, sorted data, values above the mean, and the AI insight.
2. Take a screenshot of the terminal output.
3. Save it as `output_screenshot.png` in the project folder if you want to include it in the repository.
4. Do not create a fake screenshot; capture your own actual program execution.

## Viva preparation

- **What is NumPy?** A Python library used for numerical calculations and arrays.
- **What is an array?** A data structure that stores values in an organized form.
- **What is mean?** The average; sum of values divided by the number of values.
- **What is median?** The middle value after sorting the data.
- **What are maximum and minimum?** The largest and smallest values.
- **What does `np.sort()` do?** It returns the values in ascending order.
- **What does `data_array > mean` do?** It selects values greater than the mean.
- **Why use functions?** To divide the program into reusable, understandable tasks.
- **What is an API?** A way for one program to communicate with another service.
- **Why use `.env`?** To keep the API key outside the source code.
- **Why is `.env` in `.gitignore`?** To prevent accidentally publishing the secret key.

## Assignment checklist

- [ ] Entered at least 10 valid numbers
- [ ] Tested invalid input
- [ ] Checked all five statistics
- [ ] Checked ascending order and values above mean
- [ ] Added a valid Groq API key in local `.env`
- [ ] Received the AI insight
- [ ] Captured a real output screenshot
- [ ] Verified `.env` is not staged or uploaded
- [ ] Pushed the project to a public GitHub repository
- [ ] Submitted the repository link
