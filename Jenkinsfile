
pipeline {
    agent any

    environment {
        PYTHON = '/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14'
    }

    stages {

        stage('Check Python') {
            steps {
                echo 'Checking Python version...'
                sh '$PYTHON --version'
            }
        }

        stage('Clean Virtual Environment') {
            steps {
                echo 'Removing old virtual environment...'
                sh 'rm -rf .venv'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                echo 'Creating fresh Python virtual environment...'
                sh '''
                    $PYTHON -m venv .venv
                    .venv/bin/python --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Upgrading pip and installing dependencies...'
                sh '''
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Django System Check') {
            steps {
                echo 'Running Django system check...'
                sh '.venv/bin/python manage.py check'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running Django tests...'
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

        always {
            echo 'Jenkins pipeline execution finished.'
        }
    }
}
