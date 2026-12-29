# Changelog

## 3.2.2

- A wrong value in a project file now stops the command with exit code 2 and names the field.
- `nan` and `inf` are refused on the command line, in CSV files and in KPI figures.
- No command saves a project file that it would then refuse to open.
- The plugin ZIP and npm package contain every file the README links to.

Upgrading from 3.2.1: amounts, durations and percentages written in quotes, such as `"budget": "1000"`, are now refused. An id written as a number, such as `"id": 1`, still works.
