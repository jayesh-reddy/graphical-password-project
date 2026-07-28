#!/usr/bin/env python

"""
Production deployment script for Graphical Password Authentication System
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ Success: {description}")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {description}")
        print(f"Return code: {e.returncode}")
        if e.stdout:
            print(f"STDOUT: {e.stdout}")
        if e.stderr:
            print(f"STDERR: {e.stderr}")
        return False

def main():
    """Main deployment function"""
    print("Graphical Password Authentication System - Production Deployment")
    print("="*60)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("Error: manage.py not found. Please run this script from the Django project root.")
        sys.exit(1)
    
    # Deployment steps
    steps = [
        ("python --version", "Check Python version"),
        ("pip show django", "Check Django installation"),
        ("python manage.py check --deploy", "Run Django deployment checks"),
        ("python manage.py migrate", "Run database migrations"),
        ("python manage.py collectstatic --noinput --clear", "Collect static files"),
        ("python manage.py runserver 0.0.0.0:8000", "Start production server")
    ]
    
    success_count = 0
    for command, description in steps:
        if run_command(command, description):
            success_count += 1
        else:
            print(f"\n⚠️  Step failed: {description}")
            if "runserver" not in command:
                print("Continuing with next step...")
            else:
                print("Server startup failed - stopping deployment")
                break
    
    print(f"\n{'='*60}")
    print(f"Deployment Summary: {success_count}/{len(steps)} steps completed successfully")
    
    if success_count == len(steps):
        print("🎉 Deployment completed successfully!")
        print("📱 Application is running at: http://127.0.0.1:8000")
        print("🔧 For production deployment, consider using Gunicorn + Nginx")
    else:
        print("⚠️  Deployment completed with errors. Please check the logs above.")
    
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
