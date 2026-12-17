
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/mohammediqbalv/jenkins_django_demo.git'
            }
        }

        stage('Check Python') {
            steps {
                sh 'python3 --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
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

