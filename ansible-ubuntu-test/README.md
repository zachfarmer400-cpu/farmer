# Ansible Ubuntu Test Script

A simple Ansible playbook to test connectivity to an Ubuntu server from WSL.

## Prerequisites

1. Install Ansible in WSL:
   ```bash
   sudo apt update
   sudo apt install ansible -y
   ```

2. Ensure SSH access to your Ubuntu server:
   ```bash
   ssh-keygen -t rsa -b 4096  # If you don't have an SSH key
   ssh-copy-id your_username@192.168.1.100  # Copy key to server
   ```

## Configuration

1. Edit `inventory.ini` and update:
   - `ansible_host`: Your Ubuntu server's IP address
   - `ansible_user`: Your SSH username on the server
   - `ansible_ssh_private_key_file`: Path to your SSH private key (or use password)

## Usage

Run the playbook from WSL:

```bash
cd ansible-ubuntu-test
ansible-playbook -i inventory.ini playbook.yml
```

### Test connectivity first (optional):

```bash
ansible -i inventory.ini ubuntu_servers -m ping
```

## Expected Output

```
PLAY [Test Ubuntu Server Connection] *******************************************

TASK [Gathering Facts] *********************************************************
ok: [ubuntu-server]

TASK [Print success message] ***************************************************
ok: [ubuntu-server] => {
    "msg": "This test was successful"
}

TASK [Display server information] **********************************************
ok: [ubuntu-server] => {
    "msg": "Connected to ubuntu-server running Ubuntu"
}

PLAY RECAP *********************************************************************
ubuntu-server              : ok=3    changed=0    unreachable=0    failed=0
```
