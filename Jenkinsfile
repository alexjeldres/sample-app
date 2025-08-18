pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git url: 'https://github.com/alexjeldres/sample-app.git', branch: 'main'
            }
        }
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t evaluacion2-sample-app:latest .'
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                docker stop evaluacion2-sample-app || true
                docker rm evaluacion2-sample-app || true
                docker run -d --name evaluacion2-sample-app -p 8888:8888 evaluacion2-sample-app:latest
                '''
            }
        }
    }
}
