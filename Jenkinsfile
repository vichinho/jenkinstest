pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    . .venv/bin/activate
                    python -m pip install --upgrade pip
                    python -m pip install pipenv
                    python -m pipenv install
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pipenv run pytest
                '''
            }
        }

        stage('Analyze') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m py_compile app.py
                '''
            }
        }

        stage('Dependency Management') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pipenv lock
                    python -m pipenv update
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh 'echo "Deploy de prueba completado"'
            }
        }
    }

    post {
        always {
            sh 'rm -rf .venv'
        }
    }
}
