pipeline {
    agent any
    options { timestamps(); timeout(time: 30, unit: 'MINUTES') }
    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'], description: 'Navigateur')
        string(name: 'PYTEST_ARGS', defaultValue: '', description: 'Ex: -m smoke ou -m regression')
    }
    stages {
        stage('Setup') {
            steps {
                bat 'py -m venv .venv'
                bat '.venv\\Scripts\\python -m pip install -r requirements.txt'
                bat ".venv\\Scripts\\python -m playwright install ${params.BROWSER}"
            }
        }
        stage('Tests') {
            steps {
                bat 'if exist allure-results rmdir /s /q allure-results'
                bat ".venv\\Scripts\\python -m pytest --browser ${params.BROWSER} --alluredir=allure-results ${params.PYTEST_ARGS}"
            }
        }
    }
    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
        }
    }
}