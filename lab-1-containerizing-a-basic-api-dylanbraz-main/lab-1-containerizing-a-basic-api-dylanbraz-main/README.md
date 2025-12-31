[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/Ff8BwjS0)
# Lab 1: Containerizing a Basic API

<p align="center">
  <img src="https://user-images.githubusercontent.com/1393562/190876570-16dff98d-ccea-4a57-86ef-a161539074d6.svg" width=10% alt="FastAPI">
  <img src="https://user-images.githubusercontent.com/1393562/190876627-da2d09cb-5ca0-4480-8eb8-830bdc0ddf64.svg" width=10% alt="Plus">
  <img src="https://python-poetry.org/images/logo-origami.svg" width=7% alt="Poetry">
  <img src="https://user-images.githubusercontent.com/1393562/190876627-da2d09cb-5ca0-4480-8eb8-830bdc0ddf64.svg" width=10% alt="Plus">
  <img src="https://user-images.githubusercontent.com/1393562/209759111-3e98226d-d2ed-47c1-85c4-c96c7a3fbf3b.svg" width=12% alt="Docker">
</p>

- [Lab 1: Containerizing a Basic API](#lab-1-containerizing-a-basic-api)
  - [Lab Objectives](#lab-objectives)
  - [Lab Setup](#lab-setup)
    - [Github Classroom](#github-classroom)
    - [Python Dependency Management: Poetry](#python-dependency-management-poetry)
  - [Lab Requirements](#lab-requirements)
    - [Creating your lab package with Poetry](#creating-your-lab-package-with-poetry)
    - [Dependency Management](#dependency-management)
    - [API Development](#api-development)
    - [Testing and Quality Assurance](#testing-and-quality-assurance)
    - [Application Containerization](#application-containerization)
    - [Documentation](#documentation)
  - [Final Submission Structure](#final-submission-structure)
  - [Submission](#submission)
  - [Helpful Tips](#helpful-tips)
    - [Frameworks and Opinionated Systems](#frameworks-and-opinionated-systems)
    - [Adding Dependencies with Poetry](#adding-dependencies-with-poetry)
      - [Defining Dependency Groups](#defining-dependency-groups)
      - [Specifying Dependency Versions](#specifying-dependency-versions)
    - [Running commands from the poetry virtual environment](#running-commands-from-the-poetry-virtual-environment)
    - [.gitignore](#gitignore)
    - [Testing Tips](#testing-tips)
  - [Time Expectations](#time-expectations)

---

## Lab Objectives

1. Build a `FastAPI` application that supports the endpoints described in the [Requirements section](#lab-requirements).
1. Manage your project dependencies with `poetry`
1. Test your API's functionality using `pytest`
1. Create a `Dockerfile` which uses multi-stage builds to package and run your application
1. Document your work with a `README.md` for how to build, run, and test code in the app root directory.
1. Answer several short answer questions (2-3 sentences) to help solidify your understanding of this lab. There is a prompt for the questions in `SHORT-ANSWERS.md`

## Lab Setup

### Github Classroom

We will be utilizing GitHub Classroom to distribute, automatically grade, and provide feedback on your assignments.

### Python Dependency Management: Poetry

Throughout the class, we will follow the opinionated structure that is put together by the [python poetry](https://python-poetry.org/) package. You will need to install this tool on your machine by [following the instructions](https://python-poetry.org/docs/#installation). Make sure to **follow all instructions, including adding poetry to your PATH**.

It's best not to use other `python` management systems simultaneously (i.e., do not activate an anaconda environment and then create a poetry environment within the other).

Poetry is intended to manage any external packages which you may use for your application. [Check out the documentation for more tips.](https://python-poetry.org/docs/basic-usage/)

## Lab Requirements

We have listed the requirements of the lab in the logical order you should approach it.

### Creating your lab package with Poetry

Once you have installed `poetry`, you can use the following command from within your `lab1` folder to create a boilerplate project structure.

```{bash}
poetry new lab1 --name src
```

Poetry will create the following folder structure; your repository should look like the following:

```text
.
└── lab1-containerizing-a-basic-api-<yourGithubUsername>
  ├── lab1
  │  ├── README.md
  │  ├── poetry.lock
  │  ├── pyproject.toml
  │  ├── src
  │  │   └── __init__.py
  │  └── tests
  │      └── __init__.py
  ├── SHORT-ANSWER.md
  ├── README.md
  ├── .github/
  └── .gitignore
```

**Do not delete the `.github/` directory, this will break your autograder and you will automatically get `0%` on your assignment**

### Dependency Management

- [ ] Use `poetry` to initialize and manage your development environment and package dependencies
  - [ ] Add the following as dependencies
      | Package | Version  |
      |---------|----------|
      | Python  | ~3.11    |
      | FastAPI | ^0.112.2 |

  - [ ] Add the following as development dependencies
      | Package | Version |
      |---------|---------|
      | pytest  | ^8.3.2  |
      | ruff    | ^0.6.2  |
  - Review the [Adding Dependencies with Poetry](#adding-dependencies-with-poetry) section for helpful tips
  - When you add `FastAPI` make sure to add the `extras` of `[standard]`, this can be done by specifying `fastapi["standard"]` when you are adding it as a dependency.

### API Development

- [ ] Create a `FastAPI` application named `app` with the following constraints:
  - [ ] `/health` endpoint
    - [ ] Is a `GET` endpoint
    - [ ] Return the static structure of

        ```json
        {
          "status": "healthy"
        }
        ```

  - [ ] `/hello` endpoint
    - [ ] Is a `GET` endpoint
    - [ ] takes a query parameter `name`
    - [ ] Returns a properly formatted JSON string of

        ```json
        {
          "message": "Hello [VALUE]"
        }
        ```

        where `[VALUE]` is the user's inputted query parameter `name`.
    - [ ] Your application should raise an error if the query parameter `name` is not specified and send an appropriate HTTP status code to the client
  - [ ] `/` endpoint
    - [ ] Returns `Not Found` to the requester.
    - Your application should raise an HTTP exception and send the appropriate HTTP status code to the client
    - You do not necessarily have to implement this yourself
  - [ ] `/docs` endpoint
    - [ ] browsable while API is running
    - [ ] Serves the corresponding OpenAPI documentation
  - [ ] `/openapi.json`
    - [ ] browsable while API is running
    - [ ] returns a `json` object that meets the OpenAPI specification version `3+`

### Testing and Quality Assurance

Utilize `pytest`-based testing to create the following test suites **including but are not limited to**:

- [ ] Test that all endpoints respond correctly to the right inputs
- [ ] Test that all endpoints respond correctly to the incorrect inputs
- [ ] Test the endpoints with a variety of values.
- [ ] Any other tests that you believe will demonstrate that your API is functioning as needed

### Application Containerization

Containerize your application with Docker:

- [ ] Utilize a multi-stage `Dockerfile` build to reduce image sizes
  - [Follow this tutorial to create a multistage build with Poetry](https://gabnotes.org/lighten-your-python-image-docker-multi-stage-builds/)
  - *Note*: This tutorial is not perfect. Leverage what you learn in class for your implementation.
  - Follow `Dockerfile` best practices for reducing image sizes concern `apt` cache, `pip` cache, ordering of `COPY` commands, etc. [Dockerfile Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
- [ ] Your executed docker container has the API hosted and accessible on port `8000` on your local machine
- [ ] Do not use `poetry run [COMMAND]` for the final `CMD` of your docker container, especially when using multi-stage builds where you are isolating your build requirements from your runtime requirements.
  - [Deploying FastAPI with Docker](https://fastapi.tiangolo.com/deployment/docker/#fastapi-in-containers-docker)
- [ ] Use `uvicorn` to launch your server. Do not use the `fastapi run` command to start your API server

### Documentation

Document your work in a well-formatted `README.md` within the `lab1/` directory.

- [ ] You should describe how to do the following:
  - [ ] What your application does
  - [ ] How to build your application
  - [ ] How to run your application
  - [ ] How to test your application

Answer the questions provided in your `SHORT-ANSWERS.md` with 2-3 succinct sentences for each question

## Final Submission Structure

```{text}
.
├── .github
│   └── autogenerated_files_do_not_worry/
├── README.md
├── SHORT-ANSWER.md
└── lab1
    ├── Dockerfile
    ├── README.md
    ├── poetry.lock
    ├── pyproject.toml
    ├── src
    │   ├── __init__.py
    │   └── main.py
    └── tests
        ├── __init__.py
        └── test_src.py
```

## Submission

| **Criteria**                | **0%**                  | **50%**                                                                             | **90%**                                                                  | **100%**                                                           |
|-----------------------------|-------------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------|--------------------------------------------------------------------|
| **Dependency Requirements** | No Dependencies Defined | Only Defined Main Dependencies and not Development Dependencies                     | Missing some dependency definitions                                      | All Criteria Met                                                   |
| **Functional API**          | No Endpoints Work       | Some Endpoints Functional                                                           | Most Endpoints Functional                                                | All Criteria Met                                                   |
| **Docker Practices**        | No Dockerfile           | Dockerfile exists but is not functional or does not fit criteria (i.e., multistage) | Dockerfile fulfills most requirements but does not follow best practices | All Criteria Met                                                   |
| **Testing**                 | No Testing is done      | Minimal amount of testing done                                                      | Only "happy path" tested and with minimal cases                          | All Criteria Met                                                   |
| **Documentation**           | No Documentation exists | Very weak documentation                                                             | Documentation missing some elements                                      | All Criteria Met                                                   |
| **Short-Answer Questions**  | No Questions Attempted  | Minimal or incorrect answers                                                        | Mostly well thought through answers but may be missing some points       | Clear and succinct answers that demonstrate understanding of topic |

All code will be graded off your repo's `main` branch. Do not merge the autogenerated `feedback` branch that is created by github. TAs will use that to submit feedback

## Helpful Tips

### Frameworks and Opinionated Systems

Throughout the class, we will be using a REST API framework - [FastAPI](https://fastapi.tiangolo.com/). We can set the expectation that the framework will handle some of our concerns.

As you review the [Lab Requirements](#lab-requirements) keep this in mind: ***Try to keep everything as simple as possible while achieving the goals.***

### Adding Dependencies with Poetry

#### Defining Dependency Groups

The Poetry framework allows for external dependencies to be added in different groups to help better control which packages will be necessary for your specific type of work.

In our case, we want to separate our development dependencies (typically known as dev dependencies) from our production dependencies (typically known as prod dependencies).

Poetry defines the production dependencies as those that are in the "main" dependency group, this is implicitly defined in the `pyproject.toml` file.
All of the development dependencies should go with the `dev` group.

[Review the documentation for how Poetry defines to properly organize your `dev` group for all version of Poetry since version `1.2.0`](https://python-poetry.org/docs/managing-dependencies/#dependency-groups)

#### Specifying Dependency Versions

You will need to add specific versions of packages for this assignment, Poetry supports Semantic Versioning, [consult this documentation page for more information](https://python-poetry.org/docs/dependency-specification/).

For certain dependencies, it may be easier to manually edit the `pyproject.toml` file and utilize [the following syntax](https://python-poetry.org/docs/cli/#lock) to refresh the `poetry.lock` file.

### Running commands from the poetry virtual environment

Follow the guide here to [install Poetry on your machine](https://python-poetry.org/docs/master/#installing-with-the-official-installer)
You should also read up on the [basic usage of Poetry](https://python-poetry.org/docs/basic-usage/).

`poetry` allows you to run scripts directly from its environment in a controlled fashion:

```bash
poetry run uvicorn main:app --reload
```

This will run the [uvicorn](https://www.uvicorn.org/) application within the context of the virtual environment created by poetry without having to source/activate the environment.

You can also activate the virtual environment within your shell by running the `poetry shell` command; this will allow your to run all your commands directly within your shell without needing to preempt each command with `poetry run`.

### .gitignore

Add a `.gitignore` file to the root of your repo with the following:

<https://github.com/github/gitignore/blob/main/Python.gitignore>

### Testing Tips

You can utilize `poetry` to run `pytest` through the command `poetry run pytest`.
Your testing scripts should be in the directory generated by `poetry`.
[FastAPI has a great testing tutorial you should read.](https://fastapi.tiangolo.com/tutorial/testing/)

## Time Expectations

| Previous Experience                                        | Time Estimate |
| ---------------------------------------------------------- | ------------- |
| Background with Docker, API Development, Poetry, Git, etc. | 2-4 hours     |
| Background with Git + API Development in Python or Docker  | 8 hours       |
| No prerequisite background                                 | 20-30 hours   |
