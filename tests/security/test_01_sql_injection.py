def test_search_does_not_treat_input_as_sql(client):
    response = client.get("/products", params={"search": "%' OR 1=1 --"})
    assert response.status_code == 200
    assert response.json() == []
