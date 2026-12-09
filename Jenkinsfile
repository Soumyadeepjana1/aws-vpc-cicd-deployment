
pipeline {
    agent any

    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REGISTRY = '790522494803.dkr.ecr.ap-south-1.amazonaws.com'
        ECR_REPOSITORY = 'aws-vpc-python-app'
        IMAGE_TAG = "${BUILD_NUMBER}"

        EC2_HOST = '13.201.117.2'
        EC2_USER = 'ubuntu'
        CONTAINER_NAME = 'python-web-app'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Application Test') {
            steps {
                sh '''
                    python3 -m py_compile aws-vpc-cicd/app/app.py
                    echo "Python test successful"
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

        stage('Deploy to EC2') {
            steps {
                sshagent(credentials: ['ec2-ssh-key']) {
                    sh """
                        ssh -o StrictHostKeyChecking=no \
                        ${EC2_USER}@${EC2_HOST} '
                            set -e

                            echo "Pulling latest image from ECR"

                            sudo docker pull ${ECR_REGISTRY}/${ECR_REPOSITORY}:latest

                            echo "Removing old container"

                            sudo docker rm -f ${CONTAINER_NAME} || true

                            echo "Starting new container"

                            sudo docker run -d \
                                --name ${CONTAINER_NAME} \
                                --restart unless-stopped \
                                -p 5000:5000 \
                                ${ECR_REGISTRY}/${ECR_REPOSITORY}:latest

                            echo "Deployment successful"
                        '
                    """
                }
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
