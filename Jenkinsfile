pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                // This explicitly clones your repo into the workspace
                checkout scm
            }
        }
        stage('Build Docker Image') {
            steps {
                // Your commented Dockerfile build command
                sh 'docker build -t my-aws-app:latest .'
            }
        }
    }
}
