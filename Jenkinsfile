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
                sh 'test -f scripts/zap_scan.py'
            }
        }

        stage('Analyze') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQubeLocal') {
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }

        stage('Security Test') {
            steps {
                echo 'Analizando dependencias con OWASP Dependency-Check'

                sh 'mkdir -p reports/dependency-check'

                dependencyCheck(
                    odcInstallation: 'Dependency-Check',
                    nvdCredentialsId: 'nvd-api-key',
                    additionalArguments: '--scan . --enableExperimental --format ALL --out reports/dependency-check --project "DevSecOps Flask"'
                )

                dependencyCheckPublisher(
                    pattern: 'reports/dependency-check/dependency-check-report.xml',
                    skipNoReportFiles: true
                )

                echo 'Ejecutando analisis de seguridad con OWASP ZAP'
                sh 'python3 scripts/zap_scan.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Simulando despliegue de la aplicacion'
                sh 'mkdir -p entorno-pruebas'
                sh 'cp app.py requirements.txt entorno-pruebas/'
                sh 'ls -l entorno-pruebas/'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
        }
    }
}
