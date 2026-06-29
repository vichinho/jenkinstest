pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh 'python3 --version'
                sh 'pipenv install'
            }
        }

        stage('Test') {
            steps {
                sh 'pipenv run pytest'
            }
        }

        stage('Analyze') {
            steps {
                sh 'pipenv run python -m py_compile app.py'
            }
        }

        stage('Dependency Management') {
            steps {
                sh 'pipenv lock'
                sh 'pipenv update'
            }
        }

        stage('Deploy') {
            steps {
                sh 'echo "Deploy de prueba completado"'
            }
        }
    }
}
