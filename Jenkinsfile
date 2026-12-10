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
        echo '=== БИЛД ВЫПОЛНЯЕТ НОВЫЙ ДЖЕНКИНСФАЙЛ (v1.65.2) ==='
        sh 'printenv PLAYWRIGHT_DOCKER_VERSION || true'   // метка образа изнутри
        sh 'ls /ms-playwright'                            // какие ревизии браузеров есть
        sh 'pip show playwright | head -2'
        sh 'rm -rf allure-results && mkdir -p allure-results'
        sh 'pip install -r requirements.txt'
        sh 'playwright install chromium'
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