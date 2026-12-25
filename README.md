# Serving an ML model on Kubernetes

A scikit-learn Iris classifier served by FastAPI, running on a local k3d cluster.
Run everything inside WSL2 from this folder, with Docker running. Needs `kubectl` and `k3d`.

## 1. Deploy
```bash
k3d cluster create mlops        # skip if the cluster already exists
docker build -t iris-api:v1 .
k3d image import iris-api:v1 -c mlops
kubectl apply -f k8s/
kubectl rollout status deployment/iris-api
```

## 2. Call the model
```bash
kubectl port-forward service/iris-api 8080:80
```
In a second terminal:
```bash
curl -X POST localhost:8080/predict -H "Content-Type: application/json" \
  -d '{"features":[5.1,3.5,1.4,0.2]}'
```

## 3. Self-healing
```bash
kubectl get pods
kubectl delete pod <one-pod-name>
kubectl get pods -w             # a new pod replaces it
```

## 4. Autoscaling
Terminal 1:
```bash
kubectl get hpa iris-api -w
```
Terminal 2 (load for about 3 minutes, Ctrl+C to stop):
```bash
kubectl run load --rm -it --restart=Never --image=busybox:1.36 -- sh -c \
'for i in 1 2 3 4 5 6 7 8; do while true; do wget -q -O /dev/null --header="Content-Type: application/json" --post-data="{\"features\":[5.1,3.5,1.4,0.2]}" http://iris-api/predict; done & done; sleep 180'
```
Scaling down takes about 5 minutes after the load stops.

## 5. Update and roll back
```bash
docker build -t iris-api:v2 --build-arg MODEL_VERSION=v2 --build-arg N_TREES=100 .
k3d image import iris-api:v2 -c mlops
kubectl set image deployment/iris-api api=iris-api:v2
kubectl rollout status deployment/iris-api
kubectl rollout undo deployment/iris-api     # back to v1
```
Restart the port-forward after an update, then check `model_version` in the response.

## Clean up
```bash
k3d cluster delete mlops
```
