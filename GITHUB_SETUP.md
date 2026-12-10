# GitHub Upload Steps

1. Sign in to your own GitHub account.
2. Select **New repository**.
3. Repository name: `Student-Marks-Management-Project`.
4. Choose Public or Private as instructed by your teacher.
5. Create the repository.
6. Upload all project files and the `output` folder, or use Git commands below.
7. Commit the files and copy the repository URL for assignment submission.

## Git commands
Open a terminal inside this project folder and run:

```bash
git init
git add .
git commit -m "Add Student Marks Management project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Student-Marks-Management-Project.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Do not share your password or access token with anyone.

## Before submitting
- [ ] Replace the team placeholders in README.md with actual student names and roll numbers.
- [ ] Run `python main.py` on your own computer.
- [ ] Test display, add, search, analysis, and save options.
- [ ] Confirm that `students.csv` is included.
- [ ] Include screenshots from your own run if your teacher requires them.
- [ ] Paste your actual GitHub repository URL in the assignment.
