pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }

    stages {
        stage('Test') {
            steps {
                sh 'docker compose -p microfin run --rm --build --no-deps backend python -m pytest -q'
            }
        }
        stage('Build') {
            steps {
                sh 'docker compose -p microfin build'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose -p microfin up -d'
            }
        }
        stage('Health check') {
            steps {
                sh '''
                  sleep 15
                  docker compose -p microfin exec -T backend python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health/database')"
                '''
            }
        }
    }
}