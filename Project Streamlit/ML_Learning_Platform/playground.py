import numpy as np
import plotly.express as px
import streamlit as st
from sklearn.datasets import make_blobs, make_classification, make_regression
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def show_playground():
    st.title("🧪 ML Playground")
    st.write("Change the settings and see how simple machine-learning algorithms behave.")
    task = st.selectbox("Choose an experiment", ["Linear Regression", "Classification", "K-Means Clustering"])

    if task == "Linear Regression":
        st.subheader("Predict a continuous value")
        noise = st.slider("Dataset noise", 5, 50, 20)
        test_size = st.slider("Test data (%)", 10, 40, 20, step=5)
        X, y = make_regression(n_samples=180, n_features=1, noise=noise, random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size / 100, random_state=42
        )
        model = LinearRegression().fit(X_train, y_train)
        predictions = model.predict(X_test)
        c1, c2 = st.columns(2)
        c1.metric("R² score", f"{r2_score(y_test, predictions):.3f}")
        c2.metric("Mean squared error", f"{mean_squared_error(y_test, predictions):.2f}")
        plot_df = {"Feature": X[:, 0], "Actual target": y}
        fig = px.scatter(plot_df, x="Feature", y="Actual target", title="Generated regression dataset")
        order = np.argsort(X_test[:, 0])
        fig.add_scatter(x=X_test[order, 0], y=predictions[order], mode="lines", name="Model prediction")
        st.plotly_chart(fig, use_container_width=True)
        st.caption("The line shows predictions from a linear regression model trained on the training split.")

    elif task == "Classification":
        st.subheader("Predict one of two classes")
        class_sep = st.slider("Class separation", 0.5, 2.5, 1.3, step=0.1)
        test_size = st.slider("Test data (%)", 10, 40, 25, step=5)
        X, y = make_classification(n_samples=240, n_features=2, n_redundant=0,
                                   n_informative=2, n_clusters_per_class=1,
                                   class_sep=class_sep, random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size / 100, random_state=42, stratify=y
        )
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        model = LogisticRegression().fit(X_train, y_train)
        predictions = model.predict(X_test)
        st.metric("Test accuracy", f"{accuracy_score(y_test, predictions) * 100:.1f}%")
        fig = px.scatter(x=X[:, 0], y=X[:, 1], color=y.astype(str),
                         labels={"x": "Feature 1", "y": "Feature 2", "color": "Class"},
                         title="Generated classification dataset")
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Logistic Regression learns a decision boundary to separate the two classes.")

    else:
        st.subheader("Group similar data points")
        clusters = st.slider("Number of clusters (k)", 2, 6, 3)
        spread = st.slider("Cluster spread", 0.3, 2.0, 0.8, step=0.1)
        X, _ = make_blobs(n_samples=220, centers=clusters, cluster_std=spread, random_state=42)
        model = KMeans(n_clusters=clusters, n_init=10, random_state=42)
        labels = model.fit_predict(X)
        fig = px.scatter(x=X[:, 0], y=X[:, 1], color=labels.astype(str),
                         labels={"x": "Feature 1", "y": "Feature 2", "color": "Cluster"},
                         title="K-Means clustering result")
        fig.add_scatter(x=model.cluster_centers_[:, 0], y=model.cluster_centers_[:, 1],
                        mode="markers", marker={"symbol": "x", "size": 15},
                        name="Cluster centres")
        st.plotly_chart(fig, use_container_width=True)
        st.metric("Inertia", f"{model.inertia_:.2f}")
        st.caption("K-Means assigns each point to its nearest cluster centre and updates the centres iteratively.")
