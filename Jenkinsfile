pipeline {
    agent any
    options { timestamps(); timeout(time: 30, unit: 'MINUTES') }
    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'], description: 'Browser')
        string(name: 'PYTEST_ARGS', defaultValue: '', description: 'e.g. -m smoke or -m regression')
    }
    stages {
        stage('Setup') {
            steps {
                bat 'py -3.13 -m venv --clear .venv'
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