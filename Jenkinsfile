pipipeline {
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
                    // докачивает браузеры, если версия пакета и образа разошлись
                    docker.image('mcr.microsoft.com/playwright/python:v1.49.0-jammy')
                        .inside('-u root -v $WORKSPACE/.pw-browsers:/ms-playwright') {
                            sh 'rm -rf allure-results && mkdir -p allure-results'
                            sh 'pip install -r requirements.txt'
                            sh 'python -m playwright install chromium || true'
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
