
pipeline {
    agent any

    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REGISTRY = '790522494803.dkr.ecr.ap-south-1.amazonaws.com'
        ECR_REPOSITORY = 'aws-vpc-python-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test Python Application') {
            steps {
                sh '''
                    python3 -m py_compile aws-vpc-cicd/app/app.py
                    echo "Python application test successful"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    docker.build(
                        "${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}",
                        "aws-vpc-cicd/app"
                    )
                }
            }
        }

        stage('Push to Amazon ECR') {
            steps {
                script {
                    docker.withRegistry(
                        "https://${ECR_REGISTRY}",
                        "ecr:${AWS_REGION}:aws-ecr-credentials"
                    ) {
                        def image = docker.image(
                            "${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}"
                        )

                        image.push()
                        image.push("latest")
                    }
                }
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
