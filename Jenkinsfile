pipeline {
    agent any
    
    environment {
        IMAGE_NAME = "my-aws-app"
        PORT       = "5000"
    }
    
    stages {
        stage('Build Docker Image') {
            steps {
                echo "Building Docker Image..."
                sh "docker build -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Deploy on AWS EC2') {
            steps {
                echo "Cleaning up older instances..."
                sh "docker stop ${IMAGE_NAME} || true"
                sh "docker rm ${IMAGE_NAME} || true"
                
                echo "Launching application container..."
                sh "docker run -d --name ${IMAGE_NAME} -p ${PORT}:${PORT} ${IMAGE_NAME}:latest"
            }
        }
    }
}
