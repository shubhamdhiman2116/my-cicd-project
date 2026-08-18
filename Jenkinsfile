pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code...'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t my-cicd-app .'
            }
        }

        stage('Run Application') {
            steps {
                sh '''
                    docker rm -f my-cicd-container || true
                    docker run -d --name my-cicd-container -p 5000:5000 my-cicd-app
                '''
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    sleep 5
                    curl -f http://localhost:5000
                '''
            }
        }
    }
}