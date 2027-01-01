def deploy(String ns) {
    sh """
        sed -i 's/newTag: "[^"]*"/newTag: "${env.BUILD_NUMBER}"/' k8s/overlays/${ns}/kustomization.yaml
        kubectl create namespace ${ns} --dry-run=client -o yaml | kubectl apply -f -
        kubectl apply -k k8s/overlays/${ns}
        kubectl rollout status deployment/backend -n ${ns} --timeout=180s
        kubectl rollout status deployment/frontend -n ${ns} --timeout=180s
    """
}

pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }
    options { disableConcurrentBuilds() }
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
        stage('Deploy dev') {
            steps {
                sh 'docker compose -p microfin up -d'
                script { deploy('dev') }
            }
        }
        stage('Deploy preprod') {
            steps { script { deploy('preprod') } }
        }
        stage('Approve prod') {
            steps {
                timeout(time: 30, unit: 'MINUTES') {
                    input message: "Deploy build ${env.BUILD_NUMBER} to prod?", ok: 'Deploy'
                }
            }
        }
        stage('Deploy prod') {
            steps { script { deploy('prod') } }
        }
    }
}