# PJSIP VoIP IVR System Setup

This repository contains configuration and setup for a PJSIP-based VoIP IVR system.

## Large Files (Git LFS)
Due to GitHub's file size limitations, large model files and databases are tracked with Git LFS:
- Model file: qwen2.5-1.5b-instruct-q4_k_m.gguf (1.06 GB)
- Database: ivr_system_extended.db (768 MB)
- Language model: lid.176.bin (125 MB)

## Prerequisites Installation

### 1. Install PJSIP (download separately)
```bash
wget https://github.com/pjsip/pjproject/archive/refs/tags/2.14.tar.gz
tar -xvf 2.14.tar.gz
cd pjproject-2.14
./configure --enable-shared --with-python=/usr/bin/python3.12
make dep
make
sudo make install
sudo ldconfig
```

### 2. Install SWIG (download separately)
```bash
wget https://github.com/swig/swig/archive/refs/tags/v4.0.2.tar.gz
tar -xvf v4.0.2.tar.gz
cd swig-4.0.2
./autogen.sh
./configure
make
sudo make install
```

### 3. Install pjsua2 Python Bindings
```bash
cd pjproject-2.14/pjsip-apps/src/swig/python
sudo python3.12 setup.py install
```

### 4. Set Library Path
```bash
export LD_LIBRARY_PATH=/path/to/pjproject-install/lib:/path/to/pjproject/pjsip/lib:$LD_LIBRARY_PATH
```

## Testing pjsua2
```bash
python3.12 -c "import pjsua2; print('pjsua2 loaded successfully')"
```

## Repository Contents
- `ivr-system/` - IVR application code
- `activate_pjsip.sh` - Virtual environment activation script
- `python_pjsua2.sh` - Python wrapper with library paths
- Configuration and helper scripts

## Usage
See individual folders for specific usage instructions.
