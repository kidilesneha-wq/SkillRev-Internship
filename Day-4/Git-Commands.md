# Day 4 – Git Commands Practice

## 1. git switch
Used to switch between branches.

```bash
git switch feature-profile
git switch main
```

## 2. git diff
Used to compare changes between branches or files.

```bash
git diff
git diff main...feature-profile
```

## 3. git log
Used to view commit history.

```bash
git log --oneline
git log --oneline --graph --all
```

## 4. git merge
Used to combine changes from one branch into another.

```bash
git switch main
git merge feature-profile
```

## 5. git push
Used to upload local commits to GitHub.

```bash
git push origin feature-profile
git push origin main
```

## Important Concepts

- **Branch:** A separate line of development.
- **Merge:** Combines changes from different branches.
- **Merge Conflict:** Happens when Git cannot automatically combine conflicting changes.
- **Pull Request:** A request to review and merge changes into another branch.
- **Code Review:** Checking code before merging.

## Practice Status
In Progress
