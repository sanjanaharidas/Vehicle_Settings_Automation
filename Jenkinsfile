
pipeline {
    agent any

    stages {

        // Stage 1: Download project from GitHub
        stage('Checkout') {
            steps {
                echo 'Downloading Vehicle Settings Automation project...'
                checkout scm
            }
        }

        // Stage 2: Configure Python environment
        stage('Setup Python') {
            steps {
                echo 'Checking Python installation...'

                bat '"C:\\Users\\HARIDAS\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" --version'

                echo 'Creating virtual environment...'

                bat '"C:\\Users\\HARIDAS\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m venv .venv'

                echo 'Installing required packages...'

                bat '.venv\\Scripts\\python.exe -m pip install --upgrade pip'

                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        // Stage 3: Start Vehicle Settings application
        stage('Start Application') {
            steps {
                echo 'Starting Vehicle Settings application...'

                powershell '''
                    $process = Start-Process -FilePath "C:\\Users\\HARIDAS\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" `
                        -ArgumentList "-m http.server 8000 --directory app" `
                        -PassThru

                    Set-Content ".server_pid" $process.Id

                    Start-Sleep -Seconds 3

                    Write-Host "Vehicle Settings application started."
                '''
            }
        }

        // Stage 4: Execute Selenium test cases
        stage('Run Selenium Tests') {
            steps {
                echo 'Executing Selenium automation tests...'

                bat 'if not exist reports mkdir reports'

                bat '.venv\\Scripts\\python.exe -m pytest tests/test_settings.py -v -s --html=reports/report.html --self-contained-html'
            }
        }
    }

    // Post-build activities
    post {

        always {

            echo 'Performing cleanup...'

            powershell '''
                if (Test-Path ".server_pid") {
                    $serverId = Get-Content ".server_pid"

                    Stop-Process -Id $serverId -Force -ErrorAction SilentlyContinue

                    Remove-Item ".server_pid"
                }
            '''

            echo 'Archiving test reports and logs...'

            archiveArtifacts artifacts: 'reports/report.html, reports/screenshots/*.png, logs/*.log',
                             allowEmptyArchive: true
        }

        success {
            echo 'Vehicle Settings Selenium tests completed successfully!'
        }

        failure {
            echo 'Vehicle Settings Selenium tests failed. Check the console output.'
        }
    }
}
