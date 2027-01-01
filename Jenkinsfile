pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }
    environment { KUBECONFIG = '/var/jenkins_home/kubeconfig' }

    stages {
        stage('Test') {
            steps {
                sh 'docker compose -p microfin run --rm --build --no-deps backend python -m pytest -q'
            }
        }
        stage('Build') {
            steps {
                sh 'docker compose -p microfin build'
                sh 'docker tag microfin-backend localhost:5001/microfin-backend:$BUILD_NUMBER'
                sh 'docker build --build-arg VITE_API_URL= -t localhost:5001/microfin-frontend:$BUILD_NUMBER ./frontend'
            }
        }
        stage('Push') {
            steps {
                sh 'docker push localhost:5001/microfin-backend:$BUILD_NUMBER'
                sh 'docker push localhost:5001/microfin-frontend:$BUILD_NUMBER'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose -p microfin up -d'
                sh 'sed "s/:v1/:$BUILD_NUMBER/" k8s/microfin.yaml | kubectl apply -f -'
            }
        }
        stage('Health check') {
            steps {
                sh 'kubectl rollout status deployment/backend --timeout=180s'
                sh 'kubectl rollout status deployment/frontend --timeout=180s'
            }
        }
    }
}