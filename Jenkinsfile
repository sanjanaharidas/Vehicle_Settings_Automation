
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                bat 'py -3.14 --version'
                bat 'py -3.14 -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install --upgrade pip'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Start Application') {
            steps {
                powershell '''
                    $process = Start-Process -FilePath "py" `
                        -ArgumentList "-3.14 -m http.server 8000 --directory app" `
                        -PassThru
                    Set-Content ".server_pid" $process.Id
                    Start-Sleep -Seconds 3
                '''
            }
        }

        stage('Run Selenium Tests') {
            steps {
                bat 'if not exist reports mkdir reports'
                bat '.venv\\Scripts\\python.exe -m pytest tests/test_settings.py -v -s --html=reports/report.html --self-contained-html'
            }
        }
    }

    post {
        always {
            powershell '''
                if (Test-Path ".server_pid") {
                    $serverId = Get-Content ".server_pid"
                    Stop-Process -Id $serverId -Force -ErrorAction SilentlyContinue
                    Remove-Item ".server_pid"
                }
            '''

            archiveArtifacts artifacts: 'reports/report.html, reports/screenshots/*.png, logs/*.log',
                             allowEmptyArchive: true
        }
    }
}
