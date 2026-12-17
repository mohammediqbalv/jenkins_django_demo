
pipeline {
    agent any

    environment {
        PYTHON = '/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14'
    }

    stages {

        stage('Check Python') {
            steps {
                sh '$PYTHON --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    $PYTHON -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Django System Check') {
            steps {
                sh '.venv/bin/python manage.py check'
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/python manage.py test'
            }
        }
    }

    post {
        success {
            echo 'Django CI Pipeline completed successfully!'
        }

        failure {
            echo 'Django CI Pipeline failed!'
        }
    }
}
