# Docker Installation Guide for Windows

## Option 1: Docker Desktop (Recommended - Easiest)

### Step 1: Download Docker Desktop
1. Visit: https://www.docker.com/products/docker-desktop/
2. Click "Download for Windows"
3. Run the installer (Docker Desktop Installer.exe)

### Step 2: System Requirements
- Windows 10 64-bit: Pro, Enterprise, or Education (Build 19044 or higher)
- OR Windows 11 64-bit: Home or Pro version 21H2 or higher
- WSL 2 feature enabled (installer will help with this)
- Virtualization enabled in BIOS

### Step 3: Installation
1. Double-click the installer
2. Follow the installation wizard
3. When prompted, ensure "Use WSL 2 instead of Hyper-V" is selected
4. Restart your computer when installation completes

### Step 4: Verify Installation
Open PowerShell and run:
```powershell
docker --version
docker-compose --version
```

You should see version numbers if installed correctly.

### Step 5: Start Docker Desktop
1. Launch Docker Desktop from Start Menu
2. Wait for the Docker Engine to start (whale icon in system tray)
3. You're ready to use Docker!

## Option 2: Docker without Docker Desktop (Advanced)

If you can't use Docker Desktop (licensing or system requirements), you can use:

### Install Docker Engine via WSL2
1. Install WSL2:
```powershell
wsl --install
```

2. Install Ubuntu from Microsoft Store

3. Inside Ubuntu terminal:
```bash
# Update packages
sudo apt-get update

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Add your user to docker group
sudo usermod -aG docker $USER

# Start Docker
sudo service docker start
```

4. Install Docker Compose:
```bash
sudo apt-get install docker-compose-plugin
```

## Quick Test After Installation

### Test Docker:
```powershell
docker run hello-world
```

### Test Docker Compose:
```powershell
docker compose version
```

## Running the Meter OCR Project with Docker

Once Docker is installed:

```powershell
# Navigate to project directory
cd "C:\Users\hp\Desktop\OCR-MODEL INSTINCT 4"

# Build and run
docker compose up --build
```

Note: Modern Docker uses `docker compose` (space) instead of `docker-compose` (hyphen).

## Troubleshooting

### "WSL 2 installation is incomplete"
Run in PowerShell as Administrator:
```powershell
wsl --update
wsl --set-default-version 2
```

### "Virtualization is not enabled"
1. Restart computer
2. Enter BIOS (usually F2, F10, or Del during boot)
3. Find "Virtualization Technology" or "Intel VT-x" or "AMD-V"
4. Enable it
5. Save and exit BIOS

### "Docker daemon is not running"
1. Open Docker Desktop
2. Wait for it to fully start (green icon in system tray)
3. Try your command again

### Port 8000 already in use
Change the port in `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # Change 8000 to 8001 or any free port
```

## Alternative: Run Without Docker

If Docker installation is taking too long or having issues, you can run the project directly with Python (which you already have working):

```powershell
python run_local.py
```

This is actually faster for development and demos!
