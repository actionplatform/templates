variable "project" {
  type    = string
  default = "{{ cookiecutter.project_slug }}"
}

variable "stage" {
  type    = string
  default = "dev"
}

variable "region" {
  type    = string
  default = "us-east-1"
}
