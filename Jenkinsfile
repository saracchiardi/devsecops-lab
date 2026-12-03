pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Preparando aplicacion Flask'
                sh 'python3 --version'
            }
        }

        stage('Test') {
            steps {
                echo 'Verificando archivos del proyecto'
                sh 'test -f app.py'
                sh 'test -f requirements.txt'
            }
        }
    }
}
