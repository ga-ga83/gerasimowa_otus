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
                    docker.image('mcr.microsoft.com/playwright/python:v1.65.2-jammy')
                        .inside('-u root') {
                            sh 'rm -rf allure-results && mkdir -p allure-results'
                            sh 'pip install -r requirements.txt'
                            sh 'pip show playwright | head -2'   // проверка: что реально встало
                            sh 'pytest api_tests ui_tests -v --alluredir=allure-results || true'
                            sh 'chown -R 1000:1000 allure-results .pytest_cache'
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
