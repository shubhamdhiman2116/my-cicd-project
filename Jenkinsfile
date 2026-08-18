pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code...'
                git branch: 'main',
                    url: 'https://github.com/shubhamdhiman2116/my-cicd-project.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t my-cicd-app .'
            }
        }

        stage('Run Application') {
            steps {
                echo 'Running application...'
                sh 'docker rm -f my-cicd-container || true'
                sh 'docker run -d --name my-cicd-container --network jenkins-network -p 5000:5000 my-cicd-app'
            }
        }

        stage('Test Application') {
            steps {
                echo 'Testing application...'
                sh 'curl http://my-cicd-container:5000'
            }
        }
    }
}