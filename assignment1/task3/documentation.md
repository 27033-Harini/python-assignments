
# Task 3: Setting Up a Python Environment

## 1. Creating a Virtual Environment Using virtualenv

A virtual environment allows us to create a separate Python environment for a project. It helps manage project-specific packages without affecting other Python projects or the system-wide installation.

### Steps Followed

**Step 1: Checked the installed Python version**

Used the following command to check the installed Python version:

```powershell
py --version
```

**Step 2: Installed virtualenv**

Installed virtualenv using pip:

```powershell
py -3.14 -m pip install virtualenv
```

**Step 3: Created a virtual environment**

Moved to the Task3 folder and executed:

```powershell
py -3.14 -m virtualenv myenv
```

This created a virtual environment named `myenv` inside the Task3 folder.

**Step 4: Activated the virtual environment**

Used the following command in PowerShell:

```powershell
.\myenv\Scripts\Activate.ps1
```

Initially, PowerShell displayed an error because script execution was disabled on the system.

To resolve this, I temporarily bypassed the execution policy for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

After running this command, I executed the activation command again. The environment was activated successfully, and `(myenv)` appeared in the terminal prompt.

**Step 5: Verified the environment**

Executed the following commands:

```powershell
python --version
python -m pip --version
```

These commands helped verify the Python interpreter and pip available inside the virtual environment.

### Result

Successfully created and activated a virtual environment named `myenv` using virtualenv.

---

## 2. Installing and Switching Between Different Python Versions

Python allows multiple versions to be installed on the same machine. We can use the Python launcher (`py`) to select and run a specific version.

### Steps Followed

**Step 1: Checked the installed Python versions**

Used the following command to list the Python versions available on the system:

```powershell
py --list
```

**Step 2: Checked individual Python versions**

Used the following commands to check each installed version:

```powershell
py -3.14 --version
py -3.15 --version
```

**Step 3: Switched between Python versions**

To execute Python using version 3.14:

```powershell
py -3.14
```

To execute Python using version 3.15:

```powershell
py -3.15
```

To run a Python script using a specific version:

```powershell
py -3.14 script.py
```

or

```powershell
py -3.15 script.py
```

This allows us to choose which Python version to use without uninstalling the other versions.

### Result

Successfully installed multiple Python versions and used the Python launcher to select and run different versions.

---

## 3. Installing, Updating and Removing Packages Using pip

pip is Python's package manager. It helps install, update and remove external packages required for Python projects.

For this task, I used the `requests` package to demonstrate package management.

### Steps Followed

**Step 1: Installed a package**

Installed a specific version of the requests package:

```powershell
python -m pip install requests==2.31.0
```

**Step 2: Verified the installed package**

Used the following command to check the package details:

```powershell
python -m pip show requests
```

This displayed information such as the package name, version and installation location.

**Step 3: Updated the package**

Used the following command to upgrade requests to the latest compatible version:

```powershell
python -m pip install --upgrade requests
```

Verified the updated version using:

```powershell
python -m pip show requests
```

**Step 4: Removed the package**

Uninstalled the requests package using:

```powershell
python -m pip uninstall requests
```

Confirmed the removal using:

```powershell
python -m pip show requests
```

After uninstalling, pip indicated that the package was not found.

### Result

Successfully installed, updated and uninstalled a Python package using pip.

---

## Conclusion

Through this task, I learned how to create and activate virtual environments using virtualenv, install and switch between multiple Python versions, and manage Python packages using pip.

These steps helped me understand how Python environments and dependencies can be managed separately for different projects.
