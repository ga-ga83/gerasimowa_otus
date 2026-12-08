pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    docker.image('mcr.microsoft.com/playwright/python:v1.49.0-jammy')
                        .inside('-u root') {
                            sh 'pip install -r requirements.txt'
                            sh 'pytest tests/ -v --alluredir=allure-results || true'
                        }
                }
            }
        }
    }

    post {
        always {
            allure([
                results: [[path: 'allure-results']],
                reportBuildPolicy: 'ALWAYS'
            ])
        }
    }
}
